# server.py
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Отдаём страницу Mini App
    return render_template('index.html')

if __name__ == '__main__':
    # Запуск на порту 5000. Чтобы Telegram смог открыть, нужен внешний адрес.
    app.run(host='0.0.0.0', port=5000, debug=True)