import os
from docx import Document
from typing import List, Dict, Any

class LegalDocumentParser:
    """法律文献解析器，实现父子分段模式
    
    该类负责将法律文献（.docx格式）解析为层次化的父子分段结构，
    并支持将结构扁平化为便于嵌入和检索的段落列表。
    
    Attributes:
        documents_dir: 存放法律文献的目录路径
    """
    
    def __init__(self, documents_dir: str):
        """初始化法律文献解析器
        
        Args:
            documents_dir: 存放法律文献的目录路径
        """
        self.documents_dir = documents_dir
    
    def parse_document(self, file_path: str) -> Dict[str, Any]:
        """解析单个法律文献，返回父子分段结构
        
        将.docx文档解析为具有父子关系的分段结构，每个分段包含标题、内容和层级信息。
        
        Args:
            file_path: 法律文献的文件路径
            
        Returns:
            Dict[str, Any]: 包含文档标题、子分段、内容和元数据的字典结构
            结构示例：
            {
                "title": "文档名称",
                "children": [
                    {
                        "title": "第一章 总则",
                        "children": [],
                        "content": "第一条 为了...",
                        "level": 1
                    }
                ],
                "content": "文档前言...",
                "metadata": {
                    "file_path": "文件路径",
                    "total_paragraphs": 100
                },
                "level": 0
            }
        """
        doc = Document(file_path)
        document_name = os.path.basename(file_path).replace('.docx', '')
        
        # 初始化文档结构，根节点为文档本身
        document_structure = {
            "title": document_name,
            "children": [],
            "content": "",
            "metadata": {
                "file_path": file_path,
                "total_paragraphs": len(doc.paragraphs)
            },
            "level": 0
        }
        
        # 用于跟踪当前处理的分段和分段栈，实现父子关系构建
        current_section = document_structure
        section_stack = [document_structure]
        
        # 遍历文档中的每个段落
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                continue
            
            # 检测当前段落是否为标题及其级别
            title_level = self._detect_title_level(text)
            
            if title_level > 0:
                # 是标题，创建新的分段节点
                new_section = {
                    "title": text,
                    "children": [],
                    "content": "",
                    "level": title_level
                }
                
                # 根据标题级别调整分段栈，确保正确的父子关系
                while len(section_stack) > title_level:
                    section_stack.pop()
                
                # 将新分段添加到父分段的子节点中，并将其压入栈顶
                parent_section = section_stack[-1]
                parent_section["children"].append(new_section)
                section_stack.append(new_section)
            else:
                # 是正文，添加到当前最内层分段的内容中
                if section_stack:
                    current_section = section_stack[-1]
                    current_section["content"] += text + "\n"
        
        # 清理空内容的分段，优化结构
        self._clean_empty_sections(document_structure)
        
        return document_structure
    
    def _detect_title_level(self, text: str) -> int:
        """检测标题级别，返回1-5，0表示不是标题
        
        根据法律文献的标题格式特征检测标题级别：
        - 第X编/第X章：级别1
        - 第X节：级别2
        - 第X条：级别3
        - 第X款：级别4
        - 第X项：级别5
        - 非标题格式：级别0
        
        Args:
            text: 待检测的文本
            
        Returns:
            int: 标题级别，1-5表示不同级别标题，0表示不是标题
        """
        # 法律文献标题通常以"第"开头
        if text.startswith("第"):
            # 检查是否为编/章/节级别标题
            if any(text.startswith(f"第{char}") for char in ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "章", "编", "节"]):
                if "章" in text or "编" in text:
                    return 1  # 编/章级别
                elif "节" in text:
                    return 2  # 节级别
            # 检查是否为条级别标题（1-999条）
            elif any(text.startswith(f"第{num}条") for num in range(1, 1000)):
                return 3  # 条级别
            # 检查是否为款级别标题（1-9款）
            elif any(text.startswith(f"第{num}款") for num in range(1, 10)):
                return 4  # 款级别
            # 检查是否为项级别标题（1-9项）
            elif any(text.startswith(f"第{num}项") for num in range(1, 10)):
                return 5  # 项级别
        return 0  # 不是标题
    
    def _clean_empty_sections(self, section: Dict[str, Any]):
        """递归清理空内容的分段
        
        清理规则：
        - 移除没有内容且没有子分段的空分段
        - 递归处理所有子分段
        
        Args:
            section: 待清理的分段结构
        """
        children_to_keep = []
        for child in section.get("children", []):
            # 递归清理子分段
            self._clean_empty_sections(child)
            # 只保留有内容或有子分段的分段
            if child.get("content", "").strip() or child.get("children", []):
                children_to_keep.append(child)
        # 更新子分段列表，移除空分段
        section["children"] = children_to_keep
    
    def parse_all_documents(self) -> List[Dict[str, Any]]:
        """解析指定目录下的所有法律文献
        
        遍历documents_dir目录下的所有.docx文件，解析每个文件并返回文档结构列表。
        
        Returns:
            List[Dict[str, Any]]: 所有文档的父子分段结构列表
        """
        documents = []
        for filename in os.listdir(self.documents_dir):
            if filename.endswith('.docx'):
                file_path = os.path.join(self.documents_dir, filename)
                doc_structure = self.parse_document(file_path)
                documents.append(doc_structure)
        return documents
    
    def flatten_structure(self, document: Dict[str, Any]) -> List[Dict[str, Any]]:
        """将父子结构扁平化为段落列表，便于嵌入和检索
        
        将层次化的父子分段结构转换为扁平的段落列表，每个段落包含：
        - 内容文本
        - 完整路径（从文档根目录到当前分段）
        - 分段级别
        - 所属文档标题
        
        Args:
            document: 文档的父子分段结构
            
        Returns:
            List[Dict[str, Any]]: 扁平化的段落列表
        """
        flattened = []
        
        def traverse(section, parent_path=""):
            """递归遍历分段结构，构建扁平列表
            
            Args:
                section: 当前处理的分段
                parent_path: 父分段的完整路径
            """
            # 构建当前分段的完整路径
            current_path = f"{parent_path}/{section['title']}" if parent_path else section['title']
            
            # 只添加有实际内容的分段到扁平列表中
            if section.get("content", "").strip():
                flattened.append({
                    "content": section["content"].strip(),
                    "path": current_path,
                    "level": section.get("level", 0),
                    "document_title": document["title"]
                })
            
            # 递归处理所有子分段
            for child in section.get("children", []):
                traverse(child, current_path)
        
        # 从文档根节点开始遍历
        traverse(document)
        return flattened
    
    def get_all_flattened_sections(self) -> List[Dict[str, Any]]:
        """获取所有文档的扁平化分段
        
        解析所有文档并将其结构扁平化为段落列表，用于后续的嵌入和检索。
        
        Returns:
            List[Dict[str, Any]]: 所有文档的扁平化分段列表
        """
        all_documents = self.parse_all_documents()
        all_sections = []
        
        for doc in all_documents:
            sections = self.flatten_structure(doc)
            all_sections.extend(sections)
        
        return all_sections