# app_protected.py
from flask import Flask, jsonify, request
from threading import Lock
import time

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

app = Flask(__name__)
hit_count = 0
counter_lock = Lock()

# Inisialisasi limiter (key = IP)
limiter = Limiter(key_func=get_remote_address, default_limits=[])
limiter.init_app(app)

@app.errorhandler(429)
def ratelimit_handler(e):
    return jsonify({
        "error": "rate_limit_exceeded",
        "message": "Too many requests",
        "status": 429
    }), 429

@app.route('/')
def home():
    return "Selamat datang — server ujian."

# Batasan contoh: 30 per minute & 10 per second per IP
@limiter.limit("30 per minute")
@limiter.limit("5 per second")
@app.route('/hello')
def hello():
    global hit_count
    with counter_lock:
        hit_count += 1
        current = hit_count
    time.sleep(0.01)
    return jsonify({
        "message": "Halo",
        "hits": current,
        "path": request.path
    })

@app.route('/metrics')
def metrics():
    with counter_lock:
        return jsonify({"hits": hit_count})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
