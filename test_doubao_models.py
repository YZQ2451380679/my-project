import requests

api_key = "cebf16f8-50bd-41ed-adf5-f408e465c8af"

# 尝试列出可用模型
endpoints_to_try = [
    "https://ark.cn-beijing.volces.com/api/v3/models",
    "https://ark.cn-beijing.volces.com/api/v3",
]

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

for endpoint in endpoints_to_try:
    print(f"\n=== 测试端点: {endpoint} ===")
    try:
        response = requests.get(endpoint, headers=headers, timeout=10)
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.text[:1000]}")
    except Exception as e:
        print(f"错误: {e}")

# 尝试一些常见的豆包模型名
print("\n=== 测试常见豆包模型 ===")
common_models = [
    "doubao-1-5-pro-32k-250115",
    "doubao-pro-32k",
    "doubao-general-v2",
    "doubao-lite-4k",
    "ep-20250515162833-xxxxx",  # example endpoint format
]

url = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
for model in common_models:
    data = {
        "model": model,
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 10
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)
        if response.status_code == 200:
            print(f"✅ {model} - 可用!")
        elif "not activated" in response.text.lower() or "modelnotopen" in response.text.lower():
            print(f"⚠️  {model} - 需要开通")
        else:
            print(f"❌ {model} - {response.status_code}")
    except Exception as e:
        print(f"❌ {model} - 错误: {e}")
