from src.core.llm import chat_with_llm, multi_turn_chat

# 测试非流式输出
print("=== 测试非流式对话 ===")
response = chat_with_llm("你好", stream=False)
print(f"AI回复：{response}")

# 测试流式输出
print("\n=== 测试流式对话 ===")
response_generator = chat_with_llm("你好", stream=True)
full_response = ""

# 遍历生成器，获取完整响应
for chunk in response_generator:
    if chunk.get('response'):
        print(chunk['response'], end='', flush=True)
        full_response += chunk['response']

print("\n=== 对话结束 ===")
print(f"完整回复：{full_response}")


# # 多轮对话测试
# if __name__ == "__main__":
#     print("\n=== 交互式多轮对话 ===")
#     # 启动交互式多轮对话
#     multi_turn_chat()