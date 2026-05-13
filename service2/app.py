from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze_data():
    """Анализирует полученные данные"""
    data = request.json
    
    print(f"Service2 получил для анализа: {data}")
    
    # Анализируем данные
    result = {
        "status": "Анализ завершён",
        "received_data": data,
        "service2_info": "Данные проанализированы вторым сервисом",
        "analysis_result": "Успешно",
        "message": "Полный цикл обработки данных выполнен"
    }
    
    return jsonify(result), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "service2"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
    