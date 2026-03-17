import requests

# Thay bằng đường link thực tế bạn nhận được ở Bước 3
# Nhớ giữ lại phần đuôi /api/generate
url = "https://3565-34-16-131-119.ngrok-free.app/api/generate"

data = {
    "model": "qwen:0.5b",
    "prompt": "Viết cho tôi một bài thơ ngắn về bầu trời.",
    "stream": False
}

print("Đang gửi yêu cầu tới Colab...")
response = requests.post(url, json=data)

if response.status_code == 200:
    print("AI trả lời:")
    print(response.json()['response'])
else:
    print(f"Có lỗi xảy ra: {response.status_code}")
