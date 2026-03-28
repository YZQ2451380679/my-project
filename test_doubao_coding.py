import requests

api_key = "cebf16f8-50bd-41ed-adf5-f408e465c8af"

endpoints = [
    "https://ark.cn-beijing.volces.com/api/coding/chat/completions",
    "https://ark.cn-beijing.volces.com/api/coding/v1/chat/completions",
    "https://ark.cn-beijing.volces.com/api/coding/v1",
    "https://ark.cn-beijing.volces.com/api/coding/models",
]

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "doubao-seed-2.0-code",
    "messages": [{"role": "user", "content": "hi"}],
    "max_tokens": 10
}

for url in endpoints:
    print(f"\n=== Testing: {url} ===")
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:300]}")
    except Exception as e:
        print(f"Error: {e}")

# Also check what models are available at /coding endpoint
print("\n=== Checking /api/coding/models ===")
try:
    response = requests.get("https://ark.cn-beijing.volces.com/api/coding/models", headers=headers, timeout=15)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:1000]}")
except Exception as e:
    print(f"Error: {e}")
