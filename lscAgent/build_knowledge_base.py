#!/usr/bin/env python3
"""
法律文献知识库构建脚本
"""

from src.knowledge_base.legal_knowledge_base import LegalKnowledgeBase

def build_knowledge_base(rebuild: bool = False):
    """构建或重建法律文献知识库
    
    Args:
        rebuild: 是否重建现有知识库
    """
    print("=== 法律文献知识库构建 ===")
    
    knowledge_base = LegalKnowledgeBase()
    
    if rebuild:
        print("正在重建知识库...")
    else:
        print("正在检查并更新知识库...")
    
    knowledge_base.build_knowledge_base(rebuild=rebuild)
    
    stats = knowledge_base.get_knowledge_base_stats()
    print(f"\n=== 构建完成 ===")
    print(f"文档分段数: {stats['document_count']}")
    print(f"文档目录: {stats['documents_dir']}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="法律文献知识库构建脚本")
    parser.add_argument("--rebuild", action="store_true", help="重建整个知识库")
    
    args = parser.parse_args()
    build_knowledge_base(rebuild=args.rebuild)
