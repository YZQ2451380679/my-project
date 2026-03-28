import requests
import json

api_key = "cebf16f8-50bd-41ed-adf5-f408e465c8af"
url = "https://ark.cn-beijing.volces.com/api/v3/models"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

response = requests.get(url, headers=headers, timeout=10)
print(f"Status: {response.status_code}")

data = response.json()
print("\nAvailable models:")
for model in data.get('data', []):
    status = model.get('status', 'unknown')
    model_id = model.get('id', 'unknown')
    print(f"  - {model_id} (status: {status})")
