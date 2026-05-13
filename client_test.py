import requests
import json

# URL первого сервиса
SERVICE1_URL = "http://localhost:5000/process"

# Тестовые данные
test_data = {
    "user_id": 123,
    "action": "test_request",
    "data": "Привет от клиента!"
}

print("Отправляем тестовые данные в микросервис 1...")
response = requests.post(SERVICE1_URL, json=test_data)

print(f"Статус ответа: {response.status_code}")
print(f"Ответ от системы:\n{json.dumps(response.json(), indent=2, ensure_ascii=False)}")