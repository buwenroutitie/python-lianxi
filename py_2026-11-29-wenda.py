import json
import os
import urllib.request

URL = "https://api.deepseek.com/chat/completions"
KEY = os.environ.get("DEEPSEEK_API_KEY", "")

messages = [{"role": "system", "content": "你是老师。回答用纯文字，不要用星号、井号、美元符号等格式符号，控制在 40 字以内。"}]

while True:
    question = input("你问：")
    if question == "exit":
        break

    messages.append({"role": "user", "content": question})

    body = {
        "model": "deepseek-flash",
        "messages": messages,
    }
    payload = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(URL, data=payload, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", "Bearer " + KEY)

    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")

    result = json.loads(raw)
    answer = result["choices"][0]["message"]["content"]
    messages.append({"role": "assistant", "content": answer})

    print("它答：", answer)
    print("（这次用了", result["usage"]["total_tokens"], "个 token)")
    print()