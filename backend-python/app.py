# backend-python/app.py
from flask import Flask
from prometheus_client import start_http_server, Counter

app = Flask(__name__)
REQUESTS = Counter('python_requests_total', 'Total requests to Python service')

@app.route('/')
def hello():
    REQUESTS.inc()
    return "Hello from Python!"

if __name__ == '__main__':
    start_http_server(8000)  # Exposes metrics on port 8000
    app.run(host='0.0.0.0', port=5000)

