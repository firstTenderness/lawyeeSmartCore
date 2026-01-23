import os
from dotenv import load_dotenv

# 加载.env文件中的环境变量
load_dotenv()

# API配置
API_HOST = os.getenv("API_HOST", "0.0.0.0")
"""API服务绑定的主机地址"""

API_PORT = int(os.getenv("API_PORT", "8000"))
"""API服务监听的端口"""

API_RELOAD = os.getenv("API_RELOAD", "false").lower() == "true"
"""是否开启自动重载（开发模式）"""

API_DEBUG = os.getenv("API_DEBUG", "false").lower() == "true"
"""是否开启调试模式"""

# 知识库配置
DOCUMENTS_DIR = os.getenv("DOCUMENTS_DIR", "./法律文献")
"""法律文献存储目录"""

VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "./vector_db/legal_documents.json")
"""向量数据库文件路径"""

EMBEDDING_API_KEY = os.getenv("embedding_API_KEY")
"""文本嵌入API密钥"""

# 检索配置
DEFAULT_SEARCH_K = 5
"""默认检索结果数量"""

DEFAULT_SEARCH_WEIGHT = 0.5
"""默认向量检索权重"""

# 对话配置
DEFAULT_USER_ID = "default"
"""默认用户ID"""

MAX_HISTORY_LENGTH = 20
"""最大对话历史长度"""

MAX_RELEVANT_MEMORIES = 5
"""最大相关记忆数量"""