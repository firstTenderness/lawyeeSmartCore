"""
结构化记忆系统模块

实现了用户记忆的管理，包括短期记忆、长期记忆、事实记忆、事件记忆和情感记忆
支持记忆的添加、检索、相关度计算和对话历史管理
"""

class MemoryUnit:
    """结构化记忆单元
    
    用于存储单个记忆条目，包含内容、类型、时间戳、元数据和相关度分数
    """
    
    def __init__(self, content, memory_type="short_term", metadata=None):
        """初始化记忆单元
        
        Args:
            content: 记忆的内容文本
            memory_type: 记忆类型，可选值：short_term, long_term, fact, event, emotion
            metadata: 记忆的元数据，字典格式
        """
        self.content = content
        self.memory_type = memory_type
        self.timestamp = "current"  # 简化实现，实际应用中应使用真实时间戳
        self.metadata = metadata or {}
        self.relevance_score = 0.0  # 相关度分数，用于检索时排序
    
    def to_dict(self):
        """将记忆单元转换为字典格式
        
        Returns:
            包含记忆所有属性的字典
        """
        return {
            "content": self.content,
            "memory_type": self.memory_type,
            "timestamp": self.timestamp,
            "metadata": self.metadata,
            "relevance_score": self.relevance_score
        }


class StructuredMemorySystem:
    """结构化记忆系统
    
    管理多个用户的不同类型记忆，支持记忆的添加、检索和相关度计算
    """
    
    def __init__(self):
        """初始化记忆系统
        
        为每个用户创建不同类型的记忆存储
        """
        # 使用字典存储不同用户的记忆
        self.user_memories = {
            "default": {
                "conversations": {},  # 按会话ID存储的对话历史
                "long_term": [],   # 长期记忆：重要的事实和事件
                "facts": [],       # 事实记忆：法律条文、规则等
                "events": [],      # 事件记忆：用户经历的重要事件
                "emotions": []     # 情感记忆：用户的情绪状态
            }
        }
        
        # 记忆容量配置，防止内存占用过大
        self.memory_limits = {
            "short_term": 50,  # 短期记忆最多保存50条
            "long_term": 100,  # 长期记忆最多保存100条
            "facts": 200,      # 事实记忆最多保存200条
            "events": 100,     # 事件记忆最多保存100条
            "emotions": 50     # 情感记忆最多保存50条
        }
    
    def get_user_memories(self, user_id="default"):
        """获取指定用户的所有记忆
        
        Args:
            user_id: 用户ID，默认值为"default"
        
        Returns:
            用户的所有记忆字典
        """
        # 如果用户不存在，创建新用户的记忆存储空间
        if user_id not in self.user_memories:
            self.user_memories[user_id] = {
                "short_term": [],
                "long_term": [],
                "facts": [],
                "events": [],
                "emotions": []
            }
        return self.user_memories[user_id]
    
    def add_memory(self, user_id="default", content="", memory_type="short_term", metadata=None):
        """添加记忆到指定类别
        
        Args:
            user_id: 用户ID
            content: 记忆内容
            memory_type: 记忆类型
            metadata: 记忆元数据
        """
        user_memories = self.get_user_memories(user_id)
        
        # 创建记忆单元
        memory = MemoryUnit(content, memory_type, metadata)
        
        # 添加到对应类别的记忆列表
        user_memories[memory_type].append(memory)
        
        # 限制记忆数量，超过限制时保留最新的记忆
        if len(user_memories[memory_type]) > self.memory_limits[memory_type]:
            user_memories[memory_type] = user_memories[memory_type][-self.memory_limits[memory_type]:]
    
    def get_conversation_history(self, user_id="default", session_id=None, max_len=20):
        """获取对话历史（短期记忆）
        
        Args:
            user_id: 用户ID
            session_id: 会话ID，用于区分不同的对话会话
            max_len: 返回的最大记忆数量
        
        Returns:
            对话历史列表，格式符合LLM输入要求
        """
        user_memories = self.get_user_memories(user_id)
        
        # 如果用户记忆中没有conversations键，添加它
        if "conversations" not in user_memories:
            user_memories["conversations"] = {}
        
        # 如果提供了会话ID，使用该会话的历史，否则使用默认会话
        if session_id:
            if session_id not in user_memories["conversations"]:
                return []  # 会话不存在，返回空列表
            conversation_history = user_memories["conversations"][session_id]
        else:
            # 兼容旧版本，使用空列表
            return []
        
        # 只返回最近的max_len条对话历史
        recent_history = conversation_history[-max_len:] if len(conversation_history) > max_len else conversation_history
        
        return recent_history
    
    def update_relevance_scores(self, user_input, user_id="default"):
        """更新记忆的相关度分数
        
        基于用户输入，计算每个记忆与当前输入的相关度
        
        Args:
            user_input: 用户当前输入
            user_id: 用户ID
        """
        user_memories = self.get_user_memories(user_id)
        user_input = user_input.lower()
        
        # 计算每个记忆单元与当前输入的相关度
        for mem_type, memories in user_memories.items():
            # 跳过conversations类型，因为它存储的是对话历史，不是MemoryUnit对象
            if mem_type == "conversations":
                continue
            
            for mem in memories:
                # 确保mem是MemoryUnit对象
                if hasattr(mem, 'content'):
                    mem_content = mem.content.lower()
                    # 简单的相关度计算：关键词匹配数量
                    score = 0
                    words = user_input.split()
                    for word in words:
                        if word in mem_content:
                            score += 1
                    mem.relevance_score = score
    
    def get_relevant_memories(self, user_input, user_id="default", top_k=5):
        """获取与当前输入相关的记忆
        
        Args:
            user_input: 用户当前输入
            user_id: 用户ID
            top_k: 返回的相关记忆数量
        
        Returns:
            相关记忆列表，按相关度降序排列
        """
        # 更新所有记忆的相关度分数
        self.update_relevance_scores(user_input, user_id)
        user_memories = self.get_user_memories(user_id)
        
        # 收集所有记忆单元
        all_memories = []
        for mem_type, memories in user_memories.items():
            # 跳过conversations类型，因为它存储的是对话历史，不是MemoryUnit对象
            if mem_type == "conversations":
                continue
            
            for mem in memories:
                # 确保mem是MemoryUnit对象
                if hasattr(mem, 'relevance_score'):
                    all_memories.append(mem)
        
        # 按相关度分数降序排序
        all_memories.sort(key=lambda x: x.relevance_score, reverse=True)
        
        # 返回前top_k条相关记忆
        return all_memories[:top_k]
    
    def clear_memories(self, user_id="default", memory_type=None):
        """清空指定类型的记忆
        
        Args:
            user_id: 用户ID
            memory_type: 要清空的记忆类型，None表示清空所有类型
        """
        user_memories = self.get_user_memories(user_id)
        
        if memory_type:
            # 清空指定类型的记忆
            if memory_type in user_memories:
                user_memories[memory_type] = []
        else:
            # 清空所有类型的记忆
            for mem_type in user_memories:
                user_memories[mem_type] = []
    
    def add_conversation_turn(self, user_id="default", user_input="", ai_response="", session_id=None):
        """添加一轮对话到记忆系统
        
        Args:
            user_id: 用户ID
            user_input: 用户输入内容
            ai_response: AI回复内容
            session_id: 会话ID，用于区分不同的对话会话
        """
        # 添加到短期记忆（兼容旧版本）
        self.add_memory(
            user_id=user_id,
            content=user_input,
            memory_type="short_term",
            metadata={"role": "user"}
        )
        
        self.add_memory(
            user_id=user_id,
            content=ai_response,
            memory_type="short_term",
            metadata={"role": "assistant"}
        )
        
        # 如果提供了会话ID，也添加到对应会话的历史中
        if session_id:
            user_memories = self.get_user_memories(user_id)
            
            # 如果用户记忆中没有conversations键，添加它
            if "conversations" not in user_memories:
                user_memories["conversations"] = {}
            
            # 如果会话不存在，创建它
            if session_id not in user_memories["conversations"]:
                user_memories["conversations"][session_id] = []
            
            # 添加用户输入到会话历史
            user_memories["conversations"][session_id].append({
                "role": "user",
                "content": user_input
            })
            
            # 添加AI回复到会话历史
            user_memories["conversations"][session_id].append({
                "role": "assistant",
                "content": ai_response
            })
            
            # 限制会话历史的长度，防止内存占用过大
            max_conversation_length = 40  # 最多保存40轮对话
            if len(user_memories["conversations"][session_id]) > max_conversation_length:
                user_memories["conversations"][session_id] = user_memories["conversations"][session_id][-max_conversation_length:]