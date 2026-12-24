# lawyeeSmartCore

面向普通用户的 AI 法律助手。小程序、官网、Java 业务接口、Python 智能体四块拼在一起：业务数据走 Spring Boot + MySQL，检索与对话走 FastAPI + 大模型。

## 架构

```text
微信小程序（uni-app）           官网（Vue3 + Vite）
        │ 业务请求                    │ 展示
        ▼                             ▼
lscAPI（Spring Boot + MyBatis + MySQL + OSS）
  用户 / 证据 / 聊天历史
        │
        ▼
lscAgent（FastAPI）
  /chat          文本咨询（流式）
  /chat/image    图片咨询
  /audio/recognize 语音识别
  /search        知识库检索
```

业务接口和智能体分开部署：账号、证据、历史这些要落库的走 Java，检索、对话、语音这些依赖模型和文档处理的走 Python。

## 目录

```text
RaceCode/
├─ lscAPI/        Spring Boot 业务接口，建表脚本在 lscsql.sql
├─ lscAgent/      FastAPI 智能体：知识库、记忆、提示词、语音
│  ├─ src/knowledge_base/   文档解析、嵌入、向量库与混合检索
│  ├─ src/memory/           五类结构化记忆
│  ├─ src/prompt/           场景提示词与回复规范
│  ├─ src/audio_model/      录音转码与语音识别
│  └─ 法律文献/             19 部法律法规 docx
├─ lscProgram/    uni-app 小程序
└─ lscWeb/        Vue3 官网
```

## 数据库设计

三张表，脚本在 [lscAPI/lscsql.sql](lscAPI/lscsql.sql)。

| 表 | 作用 | 关键约束 |
| --- | --- | --- |
| `user` | 账号，仅支持微信小程序登录 | `wx_openid` 唯一索引；`email` 唯一且可空 |
| `chat_history` | 一问一答的历史 | 外键 `user_id` 级联删除；`(user_id, create_time)` 联合索引 |
| `evidence` | 证据材料的文件索引 | 外键 `user_id`；`user_id` / `evidence_type` / `create_time` 各建索引 |

几个取舍：

- 主键统一自增 `int`，业务唯一键（`wx_openid`）单独建唯一索引，不拿业务字段当主键，避免 openid 变长影响所有二级索引。
- `chat_history` 的查询基本是“某用户最近若干条”，所以建 `(user_id, create_time)` 联合索引，按最左前缀直接命中，不需要额外排序。
- `evidence` 先按用户缩小范围，再按类型和时间过滤，三个维度分别建单列索引，走组合条件时由优化器自己挑。
- 长文本（`question` / `answer`）用 `text` 不设上限；短标签（`evidence_type`）压到 `varchar(20)`，够用且省行宽。
- 字符集统一 `utf8mb4` + `utf8mb4_0900_ai_ci`，中文、emoji 都能存；时间字段用 `datetime` / `timestamp` 表示“什么时候产生、什么时候改过”。
- 除了自增和 `ON UPDATE CURRENT_TIMESTAMP`，表结构没用 MySQL 方言特性，迁到 PostgreSQL 时把 `int` 换 `integer`、自增换 `serial` / `identity`，索引与约束可以照搬。

## 后端约定

- 分层清楚：Controller 只做参数接收和返回封装，业务在 `Service` / `Impl`，SQL 在 `Mapper`，实体在 `pojo`。
- 统一返回 `Result` 结构，异常交给 `GlobalExceptionHandler` 兜底，不在 Controller 里到处 `try-catch`。
- 入参用 validation 注解校验，减少手写判空。
- 涉及外部存储的写操作要能回滚：证据先传 OSS 再写库，写库失败就把刚上传的文件删掉，不留下孤儿文件。
- 实体类用 Lombok 生成读写方法，字段与表字段一一对应，不额外造一层 DTO 去绕。

## 检索链路

1. **解析**：`python-docx` 逐段读 docx，按“编 / 章 → 节 → 条 → 款 → 项”识别标题级别，用分段栈维护父子关系，正文挂到当前最内层分段。
2. **扁平化**：深度优先遍历，每段带 `content`、完整 `path`、`level` 和所属文档标题，路径随递归下传。
3. **嵌入**：DashScope `text-embedding-v3`，文档段落和用户查询分别用 document / query 类型。
4. **混合检索**：向量余弦相似度与关键词命中各取 2k，按文档下标合并去重，`hybrid_score = 向量分 × w + 关键词分 × (1 − w)`，默认 k=5、w=0.5；嵌入服务不可用时自动降级成纯关键词检索。
5. **组装**：命中段落连同法规名与条款路径一起拼进系统提示词，回答里能说清依据出自哪部法、哪一条。

实现上值得写的几处：

- 分段栈：遇到同级别或更高级标题时先弹栈到对应深度再入栈，整棵树一次遍历建完，复杂度 O(n)。
- 扁平化用递归，路径字符串沿调用链传递，不用回头找父节点。
- 混合检索两路各取 2k 是为了避免“某一路召回、另一路没召回”的条目被丢掉；合并时用 `doc_<下标>` 当 key，天然去重。
- 余弦相似度一次算出查询向量与全库的相似度矩阵，再取 TopK；关键词检索是逐篇扫描、命中词数除以查询词数做归一化，法规规模在千条以内够用。

## 记忆

`StructuredMemorySystem` 按用户隔离，分短期、长期、事实、事件、情感五类，各自有容量上限，超了保留最新：

- 写：每轮对话写两条短期记忆，带 `session_id` 时写会话历史并截到 40 条。
- 读：把用户输入拆词，按命中词数排序取 Top5 注入提示词。
- 清：支持按用户或按类型清空，调试时不用手动删文件。

## 语音与图片

- 语音：小程序录音上传后先落临时文件，用 ffmpeg 统一转成 16kHz 单声道 WAV，校验文件头是 `RIFF....WAVE` 再送讯飞流式识别，取最终结果、清理临时文件。
- 图片：读字节转 base64，按 `text + image_url` 组装多模态消息，合同扫描场景直接要求指出风险条款。

## 前端

- 小程序：`pages` 下 home / tools / evidence / bricsLaw / records / my，公共组件只留 `title-bar`，接口地址集中在 `services/api.js`，对话区用 marked + highlight.js 渲染 Markdown。
- 官网：Vue3 + Vite，拆成导航、首页分区、服务卡片三个组件，样式统一在 `src/css/base.css`。

## 跑起来

后端业务接口：

```bash
cd lscAPI
mvn spring-boot:run
```

智能体：

```bash
cd lscAgent
uv sync
python build_knowledge_base.py   # 首次需要构建向量库
python -m uvicorn api_server:app --port 8000
```

小程序用 HBuilderX 打开 `lscProgram`，官网 `cd lscWeb && npm i && npm run dev`。模型与第三方服务的 key 走环境变量，不进仓库。

## 已知限制

- 记忆存在内存里，服务重启会丢，多人并发也会持续膨胀，后续要落 Redis / 关系库并加淘汰。
- 关键词检索按空格切词，中文效果有限，后面接分词或语义召回会更稳。
- 向量库是 JSON 文件全量比对，法规量级上来需要换专业向量库并加缓存。
- 场景判断目前靠关键词表，边界情况要补规则或用分类模型兜。
