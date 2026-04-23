from flask import Flask
from prometheus_client import Counter, Histogram, generate_latest
import time

app = Flask(__name__)

REQUEST_COUNT = Counter('app_requests_total', 'Total requests')

@app.route('/')
def home():
    REQUEST_COUNT.inc()
    return "Hello from K8s 🚀"

@app.route('/metrics')
def metrics():
    return generate_latest()

app.run(host="0.0.0.0", port=5000)