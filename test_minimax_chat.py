import sys
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')

import lazyllm

# MiniMax API Key
API_KEY = 'sk-cp-T1f79aR0uCnJG2pzoBfQ1Nlu7qwYFeMTLvWc6Ng1foMGDG1XspB1QpZXm8cOO-hqAqBgucQApYeBVvpvmH80VGHfX3EdlZqHUIczhiOCZB-JIenPVDIzmmI'

print("=== 调用 MiniMax 模型 ===")
# 指定平台和模型
online_model = lazyllm.OnlineChatModule(
    source="minimax",
    model="MiniMax-M2.7",
    base_url="https://api.minimaxi.com/v1/",
    api_key=API_KEY
)
import io
import sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

result = online_model("你好，你是谁？")
print(result)
