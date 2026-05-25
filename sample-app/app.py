from flask import Flask, Response, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import random
import time
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP Requests", ["method", "endpoint", "status"])
REQUEST_DURATION = Histogram("http_request_duration_seconds", "HTTP Request Duration", ["method", "endpoint"])


@app.route("/")
def home():
    return {"service": "sample-app", "status": "ok"}


@app.route("/health")
def health():
    return {"status": "healthy"}


@app.route("/api/data")
def get_data():
    method = "GET"
    endpoint = "/api/data"
    status = "200"
    with REQUEST_DURATION.labels(method, endpoint).time():
        time.sleep(random.uniform(0.01, 0.3))
        if random.random() < 0.05:
            status = "500"
            REQUEST_COUNT.labels(method, endpoint, status).inc()
            return {"error": "internal error"}, 500
        REQUEST_COUNT.labels(method, endpoint, status).inc()
        return {"data": "ok", "latency_ms": random.randint(10, 300)}


@app.route("/api/slow")
def slow_endpoint():
    method = "GET"
    endpoint = "/api/slow"
    delay = random.uniform(0.5, 2.0)
    status = "200"
    with REQUEST_DURATION.labels(method, endpoint).time():
        time.sleep(delay)
        if random.random() < 0.1:
            status = "504"
            REQUEST_COUNT.labels(method, endpoint, status).inc()
            return {"error": "gateway timeout"}, 504
        REQUEST_COUNT.labels(method, endpoint, status).inc()
        return {"data": "slow response", "latency_ms": int(delay * 1000)}


@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.route("/alert", methods=["POST"])
def receive_alert():
    payload = request.json
    app.logger.info("Alert received: %s", payload)
    return {"status": "acknowledged"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
