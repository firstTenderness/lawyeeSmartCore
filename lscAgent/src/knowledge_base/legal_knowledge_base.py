from typing import List, Dict, Any
from .legal_document_parser import LegalDocumentParser
from .embedding_model import TextEmbeddingModel
from .vector_database import VectorDatabase
from config import DOCUMENTS_DIR, EMBEDDING_API_KEY, VECTOR_DB_PATH, DEFAULT_SEARCH_K, DEFAULT_SEARCH_WEIGHT

class LegalKnowledgeBase:
    """法律文献知识库核心类
    整合了法律文献的解析、嵌入和检索功能。
    """
    
    def __init__(self, documents_dir: str = None, api_key: str = None):
        """初始化法律文献知识库
        
        Args:
            documents_dir: 法律文献存储目录
            api_key: 文本嵌入API密钥
        """
        self.documents_dir = documents_dir or DOCUMENTS_DIR
        self.api_key = api_key or EMBEDDING_API_KEY
        
        self.parser = LegalDocumentParser(self.documents_dir)
        self.embedding_model = TextEmbeddingModel(self.api_key)
        self.vector_db = VectorDatabase(db_path=VECTOR_DB_PATH)
        self.documents_cache = []
    
    def build_knowledge_base(self, rebuild: bool = False):
        """构建或重建法律文献知识库
        
        Args:
            rebuild: 是否重建现有知识库
        """
        if self.is_knowledge_base_exists() and not rebuild:
            print("知识库已存在，跳过构建")
            return
        
        if rebuild:
            print("正在清空现有知识库...")
            self.vector_db.clear_collection()
        
        print("开始解析法律文献...")
        self.documents_cache = self.parser.get_all_flattened_sections()
        print(f"解析完成，共获取 {len(self.documents_cache)} 个分段")
        
        print("开始生成文档嵌入向量...")
        embedded_documents = self.embedding_model.embed_documents(self.documents_cache)
        embedded_documents = [doc for doc in embedded_documents if doc['embedding']]
        print(f"嵌入完成，成功生成 {len(embedded_documents)} 个嵌入向量")
        
        self.vector_db.add_documents(embedded_documents)
        print("法律文献知识库构建完成！")
    
    def search(self, query: str, k: int = None, weight: float = None) -> List[Dict[str, Any]]:
        """执行混合检索
        
        Args:
            query: 查询文本
            k: 返回结果数量
            weight: 向量检索权重
            
        Returns:
            混合检索结果列表
        """
        k = k or DEFAULT_SEARCH_K
        weight = weight or DEFAULT_SEARCH_WEIGHT
        
        query_embedding = self.embedding_model.embed_query(query)
        
        if not query_embedding:
            print("查询嵌入生成失败，切换到关键词检索")
            return self.vector_db.keyword_search(query, k=k)
        
        return self.vector_db.hybrid_search(
            query=query,
            query_embedding=query_embedding,
            k=k,
            weight=weight
        )
    
    def similarity_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """执行向量相似度检索
        
        Args:
            query: 查询文本
            k: 返回结果数量
            
        Returns:
            相似度检索结果列表
        """
        query_embedding = self.embedding_model.embed_query(query)
        if not query_embedding:
            return []
        return self.vector_db.similarity_search(query_embedding, k=k)
    
    def keyword_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """执行关键词检索
        
        Args:
            query: 查询文本
            k: 返回结果数量
            
        Returns:
            关键词检索结果列表
        """
        return self.vector_db.keyword_search(query, k=k)
    
    def get_knowledge_base_stats(self) -> Dict[str, Any]:
        """获取知识库统计信息
        
        Returns:
            知识库统计信息
        """
        db_stats = self.vector_db.get_collection_stats()
        return {
            "document_count": db_stats["document_count"],
            "cached_sections": len(self.documents_cache),
            "documents_dir": self.documents_dir
        }
    
    def is_knowledge_base_exists(self) -> bool:
        """检查知识库是否已经存在
        
        Returns:
            知识库是否存在
        """
        import os
        return os.path.exists(VECTOR_DB_PATH) and os.path.getsize(VECTOR_DB_PATH) > 0
    
    def retrieve_relevant_documents(self, user_input: str, top_k: int = None) -> List[str]:
        """检索与用户输入相关的文档，用于LLM上下文
        
        Args:
            user_input: 用户输入
            top_k: 返回相关文档数量
            
        Returns:
            格式化的相关文档列表
        """
        top_k = top_k or DEFAULT_SEARCH_K
        results = self.search(user_input, k=top_k)
        
        relevant_docs = []
        for result in results:
            doc_info = f"【{result['metadata']['document_title']}】\n"
            doc_info += f"{result['metadata']['path']}\n"
            doc_info += f"内容：{result['content']}\n"
            doc_info += f"相关度：{result['hybrid_score']:.3f}\n"
            relevant_docs.append(doc_info)
        
        return relevant_docs