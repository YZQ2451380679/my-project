import sys
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')

import lazyllm

API_KEY = 'sk-4cbd1617d08d4dffa097055576a502de'

print("=== 调用 DeepSeek 模型 ===")
online_model = lazyllm.OnlineChatModule(
    source="deepseek",
    model="deepseek-chat",
    api_key=API_KEY
)
result = online_model("你好，你是谁？")
print(result)
