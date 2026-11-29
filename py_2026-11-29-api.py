import json
import os
import urllib.request

URL = "https://api.deepseek.com/chat/completions"
KEY = os.environ.get("DEEPSEEK_API_KEY", "")

body = {
    "model": "deepseek-flash",
    "messages": [
        {"role": "user", "content": "我是大学生，用一句话解释什么是列表"}
    ],
}

payload = json.dumps(body).encode("utf-8")

req = urllib.request.Request(URL, data=payload, method="POST")
req.add_header("Content-Type", "application/json")
req.add_header("Authorization", "Bearer " + KEY)

with urllib.request.urlopen(req, timeout=60) as resp:
    raw = resp.read().decode("utf-8")

result = json.loads(raw)

print(result["choices"][0]["message"]["content"])
print()
print("这次用量：", result["usage"])