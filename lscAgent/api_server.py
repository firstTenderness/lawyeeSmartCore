#!/usr/bin/env python3
"""
法律文献知识库API服务
"""

from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn
import base64
from src.core.llm import chat_with_llm, chat_with_image
from src.knowledge_base.legal_knowledge_base import LegalKnowledgeBase
from src.audio_model.audioController import AudioController

app = FastAPI(
    title="法律文献知识库API",
    description="提供法律文献的查询、检索和对话功能",
    version="1.0.0"
)

knowledge_base = LegalKnowledgeBase()
audio_controller = AudioController()

# 请求和响应模型
class ChatRequest(BaseModel):
    """对话请求模型"""
    user_input: str
    scenario: str = None
    user_id: str = "default"
    session_id: str = None
    stream: bool = False

class ChatResponse(BaseModel):
    """对话响应模型"""
    response: str
    scenario: str
    user_id: str

class SearchRequest(BaseModel):
    """检索请求模型"""
    query: str
    k: int = 5
    weight: float = 0.5

class SearchResult(BaseModel):
    """检索结果模型"""
    id: str
    content: str
    metadata: Dict[str, Any]
    hybrid_score: float

class KnowledgeBaseStats(BaseModel):
    """知识库统计信息模型"""
    document_count: int
    cached_sections: int
    documents_dir: str

@app.post("/chat", summary="对话接口")
def chat(request: ChatRequest):
    """与法律助手进行对话，根据stream参数决定是否使用流式输出"""
    try:
        from src.core.llm import prompt_manager
        
        # 获取实际使用的场景
        actual_scenario = request.scenario
        if actual_scenario is None:
            actual_scenario = prompt_manager.auto_detect_scenario(request.user_input)
        
        if request.stream:
            # 调用LLM生成响应（使用流式模式）
            response_generator = chat_with_llm(
                user_input=request.user_input,
                scenario=actual_scenario,
                user_id=request.user_id,
                session_id=request.session_id,
                stream=True
            )
            
            # 使用FastAPI的StreamingResponse实现流式输出
            from fastapi.responses import StreamingResponse
            import json
            
            def generate():
                for chunk in response_generator:
                    # 每个chunk是一个JSON对象，包含部分响应
                    yield f"data: {json.dumps(chunk)}\n\n"
            
            return StreamingResponse(
                generate(),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "Connection": "keep-alive"
                }
            )
        else:
            # 非流式响应
            response = chat_with_llm(
                user_input=request.user_input,
                scenario=actual_scenario,
                user_id=request.user_id,
                session_id=request.session_id,
                stream=False
            )
            
            return ChatResponse(
                response=response,
                scenario=actual_scenario,
                user_id=request.user_id
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"对话处理失败: {str(e)}")

@app.post("/search", response_model=List[SearchResult], summary="检索接口")
def search(request: SearchRequest):
    """检索相关法律文献"""
    try:
        results = knowledge_base.search(
            query=request.query,
            k=request.k,
            weight=request.weight
        )
        return [SearchResult(**result) for result in results]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"文献检索失败: {str(e)}")

@app.get("/knowledge-base/stats", response_model=KnowledgeBaseStats, summary="知识库统计")
def get_knowledge_base_stats():
    """获取知识库统计信息"""
    try:
        stats = knowledge_base.get_knowledge_base_stats()
        return KnowledgeBaseStats(**stats)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取统计信息失败: {str(e)}")

@app.get("/knowledge-base/status", summary="知识库状态")
def check_knowledge_base_status():
    """检查知识库是否存在"""
    try:
        exists = knowledge_base.is_knowledge_base_exists()
        return {
            "exists": exists,
            "message": "知识库已存在" if exists else "知识库不存在"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"检查知识库状态失败: {str(e)}")



@app.post("/chat/image", summary="图片上传对话接口")
async def chat_with_image_upload(
    text: str = Form(...),
    images: List[UploadFile] = File(...),
    stream: str = Form("false")
):
    try:
        # 将上传的图片转换为base64编码
        base64_images = []
        for image in images:
            # 读取图片内容
            image_content = await image.read()
            # 转换为base64编码
            base64_image = base64.b64encode(image_content).decode('utf-8')
            base64_images.append(base64_image)
        
        # 将字符串stream转换为布尔值
        stream_bool = stream.lower() == "true"
        
        # 根据stream参数选择流式或非流式响应
        if stream_bool:
            # 调用LLM生成响应（使用流式模式）
            response_generator = chat_with_image(
                text=text,
                base64_images=base64_images,
                stream=True
            )
            
            # 使用FastAPI的StreamingResponse实现流式输出
            from fastapi.responses import StreamingResponse
            import json
            
            def generate():
                for chunk in response_generator:
                    # 每个chunk是一个JSON对象，包含部分响应
                    yield f"data: {json.dumps(chunk)}\n\n"
            
            return StreamingResponse(
                generate(),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "Connection": "keep-alive"
                }
            )
        else:
            # 调用LLM生成响应（非流式模式）
            response = chat_with_image(
                text=text,
                base64_images=base64_images,
                stream=False
            )
            
            return {
                "response": response
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"图片上传对话处理失败: {str(e)}")

@app.post("/audio/recognize", summary="音频识别接口")
async def recognize_audio(
    audio: UploadFile = File(...)
):
    """
    上传音频文件并进行语音识别
    
    Args:
        audio: 音频文件
    
    Returns:
        识别结果
    """
    try:
        # 读取音频文件内容
        audio_content = await audio.read()
        
        # 进行音频识别
        result = audio_controller.recognize_audio(audio_content)
        
        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=500, detail=result["message"])
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"音频识别失败: {str(e)}")




if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="法律文献知识库API服务")
    parser.add_argument("--host", type=str, default="0.0.0.0", help="服务绑定的主机地址")
    parser.add_argument("--port", type=int, default=8000, help="服务监听的端口")
    parser.add_argument("--reload", action="store_true", help="开发模式，自动重载代码")
    
    args = parser.parse_args()
    
    print(f"启动法律文献知识库API服务...")
    print(f"服务地址: http://{args.host}:{args.port}")
    print(f"API文档: http://{args.host}:{args.port}/docs")
    
    uvicorn.run(
        "api_server:app",
        host=args.host,
        port=args.port,
        reload=args.reload
    )