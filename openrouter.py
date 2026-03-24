import requests

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": "Bearer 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",
    "Content-Type": "application/json"
}

messages = [{"role": "system", "content": "你是一个简洁的助手"}]

while True:
    user_input = input("你: ")

    messages.append({"role": "user", "content": user_input})

    data = {
        "model": "openrouter/free",
        "messages": messages
    }

    response = requests.post(url, headers=headers, json=data)
    reply = response.json()["choices"][0]["message"]["content"]

    print("AI:", reply)

    
    messages.append({"role": "assistant", "content": reply})
    print(response.json())

