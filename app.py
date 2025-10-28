# app.py
from flask import Flask, jsonify, request
from threading import Lock
import time

app = Flask(__name__)
hit_count = 0
counter_lock = Lock()

@app.route('/')
def home():
    return "Selamat datang — server ujian."

@app.route('/hello')
def hello():
    global hit_count
    with counter_lock:
        hit_count += 1
        current = hit_count
    # Simulasi pemrosesan ringan: 10ms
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
    # Untuk pengujian lokal (dev server) — jangan pakai ini di production publik
    app.run(host='0.0.0.0', port=5000, debug=False)
