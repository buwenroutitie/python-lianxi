import json
import os
import urllib.request

URL = "https://api.deepseek.com/chat/completions"
KEY = os.environ.get("DEEPSEEK_API_KEY", "")


def xie_pingyu(name, score):
    body = {
        "model": "deepseek-flash",
        "messages": [
            {
                "role": "system",
                "content": "你是班主任。请用一句话评价这个学生，20到30个字，只输出评语本身，不要加名字、不要用星号和井号，句子要有正常标点。",
            },
            {
                "role": "user",
                "content": f"学生：{name}，数学周测分数：{score} 分",
            },
        ],
    }
    payload = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(URL, data=payload, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", "Bearer " + KEY)
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode("utf-8")
    result = json.loads(raw)
    return result["choices"][0]["message"]["content"].strip()


if __name__ == "__main__":
    print("张三 →", xie_pingyu("张三", 72))
    print("李四 →", xie_pingyu("李四", 45))
    print("王五 →", xie_pingyu("王五", 93))