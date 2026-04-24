from flask import Flask
from redis import Redis
import os

app = Flask(__name__)
# Menghubungkan ke layanan redis yang didefinisikan di docker-compose
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    count = redis.incr('hits')
    return f'<p>Halaman ini telah dilihat {count} kali.</p>'

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
