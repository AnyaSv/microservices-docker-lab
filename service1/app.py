from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Адрес второго сервиса из переменных окружения
SERVICE2_URL = os.getenv('SERVICE2_URL', 'http://service2:5001')

@app.route('/process', methods=['POST'])
def process_data():
    """Принимает данные, обрабатывает и отправляет во второй сервис"""
    data = request.json
    
    # Логируем полученные данные
    print(f"Service1 получил: {data}")
    
    # Добавляем информацию от первого сервиса
    enriched_data = {
        "original": data,
        "service1_info": "Данные обработаны первым сервисом",
        "timestamp": "2026-05-13"
    }
    
    # Отправляем во второй сервис
    try:
        response = requests.post(
            f"{SERVICE2_URL}/analyze",
            json=enriched_data,
            timeout=5
        )
        return jsonify(response.json()), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "service1"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    