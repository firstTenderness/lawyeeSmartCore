import os
import json
from typing import List, Dict, Any
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class VectorDatabase:
    """简化的向量数据库管理，实现文档索引和检索功能
    
    基于JSON文件存储的向量数据库，支持：
    - 文档嵌入向量的存储与管理
    - 向量相似度检索
    - 关键词检索
    - 混合检索（向量+关键词）
    - 数据持久化
    
    设计特点：
    - 轻量级实现，无需外部依赖
    - 支持批量文档添加
    - 支持余弦相似度计算
    - 支持混合检索策略
    - 详细的检索结果输出
    
    Attributes:
        db_path: 向量数据库JSON文件路径
        documents: 存储文档内容列表
        embeddings: 存储嵌入向量列表（numpy数组）
        metadatas: 存储文档元数据列表
    """
    
    def __init__(self, db_path: str = "./vector_db.json"):
        """初始化向量数据库
        
        Args:
            db_path: 向量数据库JSON文件路径，默认为当前目录下的vector_db.json
        """
        self.db_path = db_path
        # 初始化存储列表
        self.documents = []  # 存储文档内容
        self.embeddings = []  # 存储嵌入向量（numpy数组）
        self.metadatas = []  # 存储文档元数据
        
        # 加载现有数据库（如果存在）
        self._load_db()
    
    def _load_db(self):
        """加载向量数据库
        
        从指定的JSON文件加载已存储的向量数据库数据，
        包括文档内容、嵌入向量和元数据。
        
        异常处理：
        - 如果文件不存在，初始化空数据库
        - 如果文件格式错误或读取失败，初始化空数据库并打印错误信息
        """
        if os.path.exists(self.db_path):
            try:
                with open(self.db_path, 'r', encoding='utf-8') as f:
                    # 读取JSON数据
                    data = json.load(f)
                    # 初始化文档内容列表
                    self.documents = data.get("documents", [])
                    # 初始化嵌入向量列表，转换为numpy数组
                    self.embeddings = [np.array(emb) for emb in data.get("embeddings", [])]
                    # 初始化元数据列表
                    self.metadatas = data.get("metadatas", [])
            except Exception as e:
                # 处理所有可能的异常
                print(f"向量数据库加载失败: {str(e)}")
                # 初始化空数据库
                self.documents = []
                self.embeddings = []
                self.metadatas = []
    
    def _save_db(self):
        """保存向量数据库
        
        将当前内存中的向量数据库数据（文档、嵌入向量、元数据）
        保存到指定的JSON文件中，实现数据持久化。
        
        注意事项：
        - 自动创建文件所在目录（如果不存在）
        - 将numpy数组转换为列表格式存储
        - 使用UTF-8编码确保中文正常保存
        """
        # 准备保存的数据结构
        data = {
            "documents": self.documents,
            # 将numpy数组转换为列表格式
            "embeddings": [emb.tolist() for emb in self.embeddings],
            "metadatas": self.metadatas
        }
        
        # 确保存储目录存在
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        # 保存到JSON文件
        with open(self.db_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """添加文档到向量数据库
        
        将包含嵌入向量的文档添加到向量数据库中，
        并自动保存到文件。
        
        Args:
            documents: 文档字典列表，每个字典必须包含：
                - content: 文档内容文本
                - embedding: 文档嵌入向量（列表格式）
                - document_title: 文档标题
                - path: 文档路径
                - level: 文档级别
        """
        if not documents:
            return
        
        # 遍历文档列表，添加到数据库
        for doc in documents:
            # 添加文档内容
            self.documents.append(doc["content"])
            # 添加嵌入向量（转换为numpy数组）
            self.embeddings.append(np.array(doc["embedding"]))
            
            # 构建并添加元数据
            metadata = {
                "document_title": doc["document_title"],
                "path": doc["path"],
                "level": doc["level"]
            }
            self.metadatas.append(metadata)
        
        # 保存到文件
        self._save_db()
        
        # 打印添加结果
        print(f"成功添加 {len(documents)} 个文档到向量数据库")
    
    def similarity_search(self, query_embedding: List[float], k: int = 5) -> List[Dict[str, Any]]:
        """向量相似度检索
        
        基于余弦相似度，从向量数据库中检索与查询向量最相似的文档。
        
        Args:
            query_embedding: 查询文本的嵌入向量（列表格式）
            k: 返回结果的数量，默认为5
            
        Returns:
            List[Dict[str, Any]]: 检索结果列表，每个结果包含：
                - id: 文档唯一标识
                - content: 文档内容
                - metadata: 文档元数据
                - distance: 向量距离（1 - 相似度）
                - score: 相似度分数（0-1）
        """
        # 检查数据库是否为空
        if not self.embeddings:
            return []
        
        # 将查询嵌入向量转换为numpy数组并调整形状
        query_emb = np.array(query_embedding).reshape(1, -1)
        # 计算查询向量与所有文档向量的余弦相似度
        similarities = cosine_similarity(query_emb, np.array(self.embeddings))[0]
        
        # 获取相似度最高的前k个文档索引
        top_indices = similarities.argsort()[::-1][:k]
        
        # 构建检索结果列表
        results = []
        for idx in top_indices:
            results.append({
                "id": f"doc_{idx}",  # 生成文档唯一标识
                "content": self.documents[idx],  # 文档内容
                "metadata": self.metadatas[idx],  # 文档元数据
                "distance": 1 - similarities[idx],  # 计算距离（1 - 相似度）
                "score": similarities[idx]  # 相似度分数
            })
        
        return results
    
    def keyword_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """关键词检索
        
        基于简单的关键词匹配，从数据库中检索包含查询关键词的文档。
        
        Args:
            query: 查询文本，将按空格分割为关键词
            k: 返回结果的数量，默认为5
            
        Returns:
            List[Dict[str, Any]]: 检索结果列表，每个结果包含：
                - id: 文档唯一标识
                - content: 文档内容
                - metadata: 文档元数据
                - distance: 匹配距离（1 - 匹配分数）
                - score: 匹配分数（0-1）
        """
        results = []
        # 将查询文本转换为小写，忽略大小写
        query_lower = query.lower()
        
        # 遍历所有文档，计算关键词匹配分数
        for idx, doc in enumerate(self.documents):
            # 将文档内容转换为小写
            doc_lower = doc.lower()
            # 初始化匹配分数
            score = 0
            
            # 计算每个关键词的匹配情况
            for word in query_lower.split():
                if word in doc_lower:
                    score += 1
            
            # 只添加匹配分数大于0的结果
            if score > 0:
                # 计算归一化分数（匹配的关键词数量 / 查询关键词总数）
                normalized_score = score / len(query_lower.split())
                results.append({
                    "id": f"doc_{idx}",
                    "content": doc,
                    "metadata": self.metadatas[idx],
                    "distance": 1 - normalized_score,
                    "score": normalized_score
                })
        
        # 按匹配分数降序排序
        results.sort(key=lambda x: x["score"], reverse=True)
        # 返回前k个结果
        return results[:k]
    
    def hybrid_search(self, query: str, query_embedding: List[float], k: int = 5, weight: float = 0.5) -> List[Dict[str, Any]]:
        """混合检索：向量相似度 + 关键词检索
        
        结合向量相似度检索和关键词检索的结果，
        使用加权平均的方式计算混合分数，返回最相关的文档。
        
        Args:
            query: 查询文本（用于关键词检索）
            query_embedding: 查询嵌入向量（用于向量检索）
            k: 返回结果的数量，默认为5
            weight: 向量检索分数的权重（0-1），关键词检索权重为1-weight
            
        Returns:
            List[Dict[str, Any]]: 混合检索结果列表，每个结果包含：
                - id: 文档唯一标识
                - content: 文档内容
                - metadata: 文档元数据
                - vector_score: 向量检索分数
                - keyword_score: 关键词检索分数
                - hybrid_score: 混合检索分数
        """
        # 执行向量相似度检索，获取k*2个结果（用于后续合并）
        vector_results = self.similarity_search(query_embedding, k=k*2)
        
        # 执行关键词检索，获取k*2个结果（用于后续合并）
        keyword_results = self.keyword_search(query, k=k*2)
        
        # 使用字典存储合并结果，避免重复
        result_dict = {}
        
        # 合并向量检索结果
        for result in vector_results:
            if result["id"] not in result_dict:
                result_dict[result["id"]] = {
                    **result,  # 复制所有现有字段
                    "vector_score": result["score"],  # 向量检索分数
                    "keyword_score": 0  # 初始化关键词分数为0
                }
        
        # 合并关键词检索结果
        for result in keyword_results:
            if result["id"] in result_dict:
                # 如果文档已存在，更新关键词分数
                result_dict[result["id"]]["keyword_score"] = result["score"]
            else:
                # 如果文档不存在，添加新条目
                result_dict[result["id"]] = {
                    **result,  # 复制所有现有字段
                    "vector_score": 0,  # 初始化向量分数为0
                    "keyword_score": result["score"]  # 关键词检索分数
                }
        
        # 计算每个文档的混合分数
        for result in result_dict.values():
            # 混合分数 = 向量分数 * 权重 + 关键词分数 * (1 - 权重)
            result["hybrid_score"] = result["vector_score"] * weight + result["keyword_score"] * (1 - weight)
        
        # 按混合分数降序排序，返回前k个结果
        sorted_results = sorted(
            result_dict.values(),
            key=lambda x: x["hybrid_score"],
            reverse=True
        )[:k]
        
        return sorted_results
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """获取集合统计信息
        
        返回向量数据库的基本统计信息，
        目前仅包含文档数量。
        
        Returns:
            Dict[str, Any]: 包含集合统计信息的字典
        """
        return {
            "document_count": len(self.documents)  # 文档数量
        }
    
    def clear_collection(self):
        """清空集合
        
        清空向量数据库中的所有数据，
        并将空数据库保存到文件。
        """
        # 清空所有存储列表
        self.documents = []
        self.embeddings = []
        self.metadatas = []
        # 保存空数据库到文件
        self._save_db()
        # 打印清空结果
        print("向量数据库集合已清空")