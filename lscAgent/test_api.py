#!/usr/bin/env python3
"""
法律文献知识库API基础测试脚本
"""

import requests
import json

# API服务器配置
API_BASE_URL = "http://0.0.0.0:8000"

def test_health_check():
    """测试健康检查端点"""
    print("=== API测试 ===")
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        if response.status_code == 200:
            print("✓ 健康检查通过")
        else:
            print(f"✗ 健康检查失败，状态码: {response.status_code}")
    except Exception as e:
        print(f"✗ 健康检查异常: {str(e)}")

def test_streaming_chat():
    """测试流式对话接口"""
    try:
        # 测试基本法律问题
        legal_query = {
            "user_input": "什么是劳动合同？",
            "user_id": "test_user"
        }
        
        print("\n=== 测试流式对话接口 ===")
        response = requests.post(f"{API_BASE_URL}/chat/stream", json=legal_query, stream=True)
        
        if response.status_code == 200:
            print("✓ 流式对话接口连接成功")
            print("AI回复:")
            
            full_response = ""
            done = False
            
            # 处理流式响应
            for line in response.iter_lines(decode_unicode=True):
                if line:
                    # 解析SSE格式，去掉"data: "前缀
                    if line.startswith('data: '):
                        data_str = line[6:]
                        try:
                            data = json.loads(data_str)
                            # 打印当前chunk的内容
                            if data.get('response'):
                                print(data['response'], end='', flush=True)
                                full_response += data['response']
                            # 检查是否完成
                            if data.get('done'):
                                done = True
                                break
                        except json.JSONDecodeError as e:
                            print(f"\n✗ 解析流式响应失败: {e}")
                            break
            
            print()
            if done:
                print("✓ 流式对话接口测试通过")
                print(f"  完整回复长度: {len(full_response)} 字符")
            else:
                print("✗ 流式对话接口未正常结束")
        else:
            print(f"✗ 流式对话接口测试失败，状态码: {response.status_code}")
    except Exception as e:
        print(f"✗ 流式对话接口异常: {str(e)}")

def test_normal_chat():
    """测试普通对话接口"""
    try:
        # 测试基本法律问题
        legal_query = {
            "user_input": "什么是劳动合同？",
            "user_id": "test_user"
        }
        
        print("\n=== 测试普通对话接口 ===")
        response = requests.post(f"{API_BASE_URL}/chat", json=legal_query)
        
        if response.status_code == 200:
            result = response.json()
            print("✓ 普通对话接口测试通过")
            print(f"  回复: {result['response'][:50]}...")
        else:
            print(f"✗ 普通对话接口测试失败，状态码: {response.status_code}")
    except Exception as e:
        print(f"✗ 普通对话接口异常: {str(e)}")

def main():
    """主测试函数"""
    # 运行基础测试
    test_health_check()
    test_streaming_chat()
    test_normal_chat()
    print("\n测试完成！")

if __name__ == "__main__":
    main()