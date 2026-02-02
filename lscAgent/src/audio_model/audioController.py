#!/usr/bin/env python3
"""
音频处理控制器
"""

import os
import uuid
import subprocess
from datetime import datetime
from typing import Dict, Any
from xfyunsdkspeech.iat_client import IatClient
import logging
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class AudioController:
    """音频处理控制器"""
    
    def __init__(self, audio_save_dir: str = "audio_files"):
        """
        初始化音频控制器
        
        Args:
            audio_save_dir: 音频文件保存目录
        """
        self.audio_save_dir = audio_save_dir
        self._ensure_dir_exists()
    
    def _ensure_dir_exists(self):
        """确保保存目录存在"""
        if not os.path.exists(self.audio_save_dir):
            os.makedirs(self.audio_save_dir, exist_ok=True)
    
    def _is_valid_wav(self, file_path: str) -> bool:
        """
        检查文件是否为有效的WAV文件
        
        Args:
            file_path: 文件路径
        
        Returns:
            是否为有效的WAV文件
        """
        try:
            # 读取文件头部
            with open(file_path, 'rb') as f:
                header = f.read(12)
            
            # 检查WAV文件头部标识
            return header.startswith(b'RIFF') and header[8:12] == b'WAVE'
        except:
            return False
    
    def _convert_to_wav(self, input_path: str) -> str:
        """
        将音频文件转换为标准WAV格式
        
        Args:
            input_path: 输入音频文件路径
        
        Returns:
            转换后的WAV文件路径
        """
        try:
            # 生成输出文件路径
            base_name = os.path.basename(input_path)
            name_without_ext = os.path.splitext(base_name)[0]
            output_path = os.path.join(self.audio_save_dir, f"{name_without_ext}_converted.wav")
            
            # 检查ffmpeg是否可用
            ffmpeg_path = 'D:\\Environment\\ffmpeg\\bin\\ffmpeg.exe'
            try:
                subprocess.run([ffmpeg_path, '-version'], capture_output=True, check=True)
                has_ffmpeg = True
            except (subprocess.SubprocessError, FileNotFoundError):
                # 尝试在PATH中查找
                try:
                    subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
                    has_ffmpeg = True
                    ffmpeg_path = 'ffmpeg'
                except:
                    has_ffmpeg = False
            
            if has_ffmpeg:
                # 使用ffmpeg转换
                # 确保输出目录存在
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                # 使用完整路径执行ffmpeg
                result = subprocess.run(
                    [ffmpeg_path, '-i', input_path,
                     '-ar', '16000', '-ac', '1', '-f', 'wav',
                     '-y', output_path],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0 and os.path.exists(output_path):
                    return output_path
                else:
                    print(f"ffmpeg转换失败: {result.stderr}")
                    return input_path
            else:
                # 如果没有ffmpeg，尝试其他方法
                # 这里可以添加其他转换方法
                return input_path
        except Exception as e:
            print(f"音频转换失败: {e}")
            return input_path
    
    def recognize_audio(self, file_content: bytes) -> Dict[str, Any]:
        """
        识别音频文件内容
        
        Args:
            file_content: 音频文件内容
        
        Returns:
            识别结果，包含文字内容等信息
        """
        try:
            # 生成唯一的临时文件名
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            unique_id = str(uuid.uuid4())[:8]
            
            # 先保存为临时文件
            temp_filename = f"temp_{timestamp}_{unique_id}.ogg"
            temp_path = os.path.join(self.audio_save_dir, temp_filename)
            
            # 保存文件
            with open(temp_path, "wb") as f:
                f.write(file_content)
            
            
            # 转换为标准WAV格式
            wav_path = self._convert_to_wav(temp_path)
            
            # 验证转换后的文件
            is_valid = self._is_valid_wav(wav_path)
            
            if not is_valid:
                # 清理临时文件
                if os.path.exists(temp_path):
                    os.remove(temp_path)
                if os.path.exists(wav_path) and wav_path != temp_path:
                    os.remove(wav_path)
                
                return {
                    "success": False,
                    "message": "音频文件转换失败，无法识别"
                }
            
            # 初始化讯飞语音识别客户端
            try:
                client = IatClient(
                    app_id=os.getenv('APP_ID'),
                    api_key=os.getenv('XF_API_KEY'),
                    api_secret=os.getenv('API_SECRET'),
                    dwa="wpgs"
                )
            except Exception as e:
                print(f"初始化讯飞客户端失败: {e}")
                # 清理临时文件
                if os.path.exists(temp_path):
                    os.remove(temp_path)
                if os.path.exists(wav_path) and wav_path != temp_path:
                    os.remove(wav_path)
                return {
                    "success": False,
                    "message": f"初始化语音识别服务失败: {str(e)}"
                }
            
            # 打开WAV文件进行识别
            with open(wav_path, 'rb') as f:
                final_text = ""
                for chunk in client.stream(f):
                    # 提取文字内容
                    if 'result' in chunk:
                        result = chunk['result']
                        status = chunk.get('status', 0)
                        
                        # 构建文字
                        words = []
                        if 'ws' in result:
                            for item in result['ws']:
                                if 'cw' in item:
                                    for cw in item['cw']:
                                        if 'w' in cw:
                                            words.append(cw['w'])
                        text = ''.join(words)
                        
                        # 只保存状态1的非空结果
                        if text and status == 1:
                            final_text = text
                        
                        # 如果是最终结果，停止
                        if status == 2:
                            break
            
            # 清理临时文件
            if os.path.exists(temp_path):
                os.remove(temp_path)
            if os.path.exists(wav_path) and wav_path != temp_path:
                os.remove(wav_path)
            
            if final_text:
                return {
                    "success": True,
                    "text": final_text,
                    "message": "音频识别成功"
                }
            else:
                return {
                    "success": False,
                    "message": "音频识别失败，未识别到内容"
                }
        except Exception as e:
            print(f"音频识别失败: {e}")
            return {
                "success": False,
                "message": f"音频识别失败: {str(e)}"
            }
