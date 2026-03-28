import sys
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')
import lazyllm

API_KEY = 'sk-cp-T1f79aR0uCnJG2pzoBfQ1Nlu7qwYFeMTLvWc6Ng1foMGDG1XspB1QpZXm8cOO-hqAqBgucQApYeBVvpvmH80VGHfX3EdlZqHUIczhiOCZB-JIenPVDIzmmI'

print("测试 MiniMax LLM...")
llm = lazyllm.OnlineChatModule(
    source="minimax",
    model="MiniMax-M2.7",
    base_url="https://api.minimaxi.com/v1/",
    api_key=API_KEY
)

print("发送请求...")
result = llm("你好，你是谁？")
print(f"结果: {result}")
