import requests

payload = {
    "model": "Qwen/Qwen2-7B-Instruct",
    "messages": [
        {
            "role": "user",
            "content": "Say hello"
        }
    ],
    "temperature": 0.1,
    "max_tokens": 100
}

response = requests.post(
    "http://localhost:8000/v1/chat/completions",
    json=payload
)

print(response.json())