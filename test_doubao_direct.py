import requests

api_key = "cebf16f8-50bd-41ed-adf5-f408e465c8af"
url = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# 测试不同模型名
models_to_test = [
    "Doubao-Seed-2.0-Code",
    "doubao-seed-2.0-code",
]

for model in models_to_test:
    print(f"\n=== 测试模型: {model} ===")
    data = {
        "model": model,
        "messages": [{"role": "user", "content": "你好，你是谁？"}],
        "max_tokens": 50
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.text[:500]}")
    except Exception as e:
        print(f"错误: {e}")
