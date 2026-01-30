"""
LLM交互核心模块

负责与大语言模型的交互，整合提示词管理、记忆系统和法律文献知识库
支持多轮对话、场景检测和相关法律文献检索
"""

import os
from dotenv import load_dotenv
from openai import OpenAI
from src.prompt.prompt import PromptManager
from src.memory.memory import StructuredMemorySystem
from src.knowledge_base.legal_knowledge_base import LegalKnowledgeBase
from config import DOCUMENTS_DIR, EMBEDDING_API_KEY

# 加载环境变量
load_dotenv()

# 从环境变量获取敏感信息，不设置默认值以保障安全
OPENAI_API_KEY = os.getenv("API_KEY")
OPENAI_BASE_URL = os.getenv("URL")
MODEL_NAME = os.getenv("MODEL_NAME")  # 模型名称

# 初始化OpenAI客户端
client = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)

# 初始化核心模块
prompt_manager = PromptManager()  # 提示词管理器，负责场景检测和提示词生成
memory_system = StructuredMemorySystem()  # 记忆系统，管理对话历史和用户记忆

# 初始化法律文献知识库
knowledge_base = LegalKnowledgeBase(
    documents_dir=DOCUMENTS_DIR,
    api_key=EMBEDDING_API_KEY
)

# 知识库状态缓存，避免重复检查
knowledge_base_ready = None


def chat_with_llm(user_input, scenario=None, user_id="default", session_id=None, stream=False):
    """与LLM进行交互，生成回答
    
    Args:
        user_input: 用户输入的问题或对话内容
        scenario: 对话场景，默认自动检测
        user_id: 用户ID，用于区分不同用户的记忆
        session_id: 会话ID，用于区分不同的对话会话
        stream: 是否使用流式输出
    
    Returns:
        如果stream=True，返回一个生成器，逐块产生JSON对象；
        否则返回完整的AI生成回答文本
    """
    # 自动检测对话场景（如果未指定）
    if scenario is None:
        scenario = prompt_manager.auto_detect_scenario(user_input)
    
    # 获取对应场景的提示词模板
    prompt = prompt_manager.get_prompt(scenario)
    
    # 获取用户的对话历史（用于上下文理解）
    conversation_history = memory_system.get_conversation_history(user_id, session_id=session_id, max_len=20)
    
    # 获取与当前输入相关的历史记忆
    relevant_memories = memory_system.get_relevant_memories(user_input, user_id, top_k=5)
    
    # 构建系统提示词，整合场景模板和相关记忆
    system_prompt = prompt["system"]
    
    # 添加相关历史记忆到系统提示词
    if relevant_memories:
        system_prompt += "\n\n【相关历史信息】："
        for mem in relevant_memories:
            system_prompt += f"\n- {mem.content}"
    
    # 如果是法律咨询场景，检索相关法律文献
    if scenario == "legal_consultant":
        global knowledge_base_ready
        
        # 检查知识库是否就绪（仅首次调用时检查一次）
        if knowledge_base_ready is None:
            if knowledge_base.is_knowledge_base_exists():
                knowledge_base_ready = True
            else:
                knowledge_base_ready = False
                print("警告：法律文献知识库不存在！")
                print("请先运行 'python build_knowledge_base.py' 构建知识库")
        
        # 只有当知识库就绪时才进行检索
        if knowledge_base_ready:
            # 从法律知识库检索相关文档
            relevant_docs = knowledge_base.retrieve_relevant_documents(user_input, top_k=5)
            if relevant_docs:
                system_prompt += "\n\n【相关法律条文】："
                for doc in relevant_docs:
                    system_prompt += f"\n{doc}"
    
    # 构建完整的对话消息
    messages = [
        {"role": "system", "content": system_prompt}
    ]
    
    # 添加历史对话上下文
    messages.extend(conversation_history)
    
    # 添加当前用户输入
    messages.append({"role": "user", "content": user_input})

    # 调用LLM生成回答
    print(f"\n=== {scenario}场景对话 ===")
    print(f"用户：{user_input}")
    print("AI回复：", end="", flush=True)
    
    # 调用OpenAI API，使用流式响应
    openai_stream = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        stream=True
    )
    
    # 处理流式输出
    full_response = ""
    first_chunk = True
    
    # 如果需要流式输出，返回生成器
    if stream:
        def generate_chunks():
            nonlocal full_response
            
            # 逐块处理OpenAI的响应
            for chunk in openai_stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    print(content, end="", flush=True)
                    
                    # 生成JSON格式的chunk
                    yield {
                        "response": content,
                        "scenario": scenario,
                        "user_id": user_id,
                        "done": False
                    }
            
            print()
            
            # 最后一块，标记为完成
            yield {
                "response": "",
                "scenario": scenario,
                "user_id": user_id,
                "done": True
            }
            
            # 更新对话历史，保存到记忆系统
            memory_system.add_conversation_turn(user_id, user_input, full_response, session_id=session_id)
        
        return generate_chunks()
    
    # 非流式输出，返回完整响应
    else:
        for chunk in openai_stream:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                full_response += content
                print(content, end="", flush=True)
        print()
        
        # 更新对话历史，保存到记忆系统
        memory_system.add_conversation_turn(user_id, user_input, full_response, session_id=session_id)
        
        return full_response


def chat_with_image(text, base64_images=None, model=None, stream=False):
    """与LLM进行交互，处理带有图片的请求
    
    Args:
        text: 用户输入的文本内容
        image_urls: 图片URL列表
        base64_images: base64编码的图片列表
        model: 要使用的模型名称，默认为配置中的MODEL_NAME
        stream: 是否使用流式输出
    
    Returns:
        如果stream=True，返回生成器，逐块产生JSON对象；
        否则返回完整的AI生成回答文本
    """
    # 使用默认模型或指定模型
    if model is None:
        model = MODEL_NAME
    
    print(f"\n=== 图片对话处理 ===")
    print(f"用户：{text}")
    if base64_images:
        print(f"Base64图片数量：{len(base64_images)}")
    print("AI回复：", end="", flush=True)
    
    # 构建消息内容
    content = [
        {
            "type": "text",
            "text": text
        }
    ]
    
    # 添加base64编码的图片
    if base64_images:
        for img in base64_images:
            content.append({
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{img}"
                }
            })
    
    # 构建完整消息
    messages = [
        {
            "role": "user",
            "content": content
        }
    ]
    
    # 调用LLM生成回答
    openai_stream = client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True
    )
    
    # 处理流式输出
    full_response = ""
    
    # 如果需要流式输出，返回生成器
    if stream:
        def generate_chunks():
            nonlocal full_response
            
            # 逐块处理OpenAI的响应
            for chunk in openai_stream:
                if chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_response += content
                    print(content, end="", flush=True)
                    
                    # 生成JSON格式的chunk
                    yield {
                        "response": content,
                        "done": False
                    }
            
            print()
            
            # 最后一块，标记为完成
            yield {
                "response": "",
                "done": True
            }
        
        return generate_chunks()
    
    # 非流式输出，返回完整响应
    else:
        for chunk in openai_stream:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                full_response += content
                print(content, end="", flush=True)
        print()
        
        return full_response


def multi_turn_chat():
    """启动交互式多轮对话
    
    提供一个简单的命令行界面，用户可以输入问题并获得AI回答
    支持exit退出和clear清空对话历史
    """
    print("欢迎使用法意智核法律顾问助手！")
    print("请输入您的法律问题，输入 'exit' 退出，输入 'clear' 清空对话历史。\n")
    
    user_id = "default"  # 默认用户ID
    
    while True:
        user_input = input("用户：")
        
        if user_input.lower() == "exit":
            print("感谢使用，再见！")
            break
        elif user_input.lower() == "clear":
            memory_system.clear_memories(user_id, "short_term")
            print("对话历史已清空！")
            continue
        
        # 调用对话函数生成回答
        chat_with_llm(user_input, user_id=user_id)