import os
from typing import List, Dict, Any

class TextEmbeddingModel:
    """文本嵌入模型封装类
    用于生成文本嵌入向量，支持单文本、批量文本和查询嵌入。
    """
    
    def __init__(self, api_key: str):
        """初始化文本嵌入模型
        
        Args:
            api_key: 文本嵌入API密钥
        """
        self.api_key = api_key
        self._init_embedding_service()
        self.model_name = "text-embedding-v3"
    
    def _init_embedding_service(self):
        """初始化嵌入服务"""
        import dashscope
        self.dashscope = dashscope
        self.dashscope.api_key = self.api_key
    
    def get_embedding(self, text: str) -> List[float]:
        """获取单个文本的嵌入向量
        
        Args:
            text: 要嵌入的文本
            
        Returns:
            嵌入向量列表，失败返回空列表
        """
        try:
            response = self.dashscope.TextEmbedding.call(
                model=self.model_name,
                input=text,
                text_type="document"
            )
            if response.status_code == 200 and response.output and response.output.get('embeddings'):
                return response.output['embeddings'][0]['embedding']
            else:
                print(f"嵌入生成失败: {response.message}")
                return []
        except Exception as e:
            print(f"嵌入生成异常: {str(e)}")
            return []
    
    def get_embeddings(self, texts: List[str]) -> List[List[float]]:
        """批量获取文本嵌入向量
        
        Args:
            texts: 要嵌入的文本列表
            
        Returns:
            嵌入向量列表
        """
        embeddings = []
        for text in texts:
            embedding = self.get_embedding(text)
            embeddings.append(embedding)
        return embeddings
    
    def embed_documents(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """为文档列表添加嵌入向量
        
        Args:
            documents: 包含content字段的文档列表
            
        Returns:
            添加了embedding字段的文档列表
        """
        texts = [doc["content"] for doc in documents]
        embeddings = self.get_embeddings(texts)
        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            doc["embedding"] = embedding
        return documents
    
    def embed_query(self, query: str) -> List[float]:
        """为查询文本获取嵌入向量
        
        Args:
            query: 查询文本
            
        Returns:
            查询嵌入向量，失败返回空列表
        """
        try:
            response = self.dashscope.TextEmbedding.call(
                model=self.model_name,
                input=query,
                text_type="query"
            )
            if response.status_code == 200 and response.output and response.output.get('embeddings'):
                return response.output['embeddings'][0]['embedding']
            else:
                print(f"查询嵌入生成失败: {response.message}")
                return []
        except Exception as e:
            print(f"查询嵌入生成异常: {str(e)}")
            return []