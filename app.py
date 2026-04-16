from flask import Flask, render_template, jsonify, request
import random

import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
last_status = {}

# ГОЛОВНА СТОРІНКА
@app.route("/")
def index():
    return render_template("index.html")

# DASHBOARD
@app.route("/dashboard")
def dashboard():
    data = {
        "temperature": 24,
        "humidity": 47,
        "status": "Норма"
    }

    devices = []

    return render_template("dashboard.html", data=data, devices=devices)


# 🔥 ВСТАВ СЮДИ
@app.route("/check")
def check():
    return "WORKS"


@app.route("/report")
def report():
    return render_template("report.html")

# API (імітація сенсора)
@app.route("/api/data")
def api_data():
    device_id = request.args.get("device_id", "1")

    # різні дані для різних пристроїв
    if device_id == "1":
        temp = random.randint(20, 25)
        hum = random.randint(40, 50)

    elif device_id == "2":
        temp = random.randint(24, 30)
        hum = random.randint(45, 60)

    elif device_id == "3":
        temp = random.randint(18, 26)
        hum = random.randint(35, 55)

    else:
        temp = random.randint(20, 28)
        hum = random.randint(40, 60)

    # 👇 ВСЕ ЦЕ МАЄ БУТИ ВСЕРЕДИНІ ФУНКЦІЇ
    status = "Норма"

    if temp > 27 or hum > 65:
        status = "Критично"

    # 🔔 перевірка зміни статусу
    prev_status = last_status.get(device_id)

    if status == "Критично" and prev_status != "Критично":
        send_email(f"Критично! Температура: {temp}, Вологість: {hum}")

    # зберігаємо статус
    last_status[device_id] = status

    return jsonify({
        "temperature": temp,
        "humidity": hum,
        "status": status
    })

# ЗАПУСК СЕРВЕРА
if __name__ == "__main__":
    app.run(debug=True)

# ФУНКЦІЯ ВІДПРАВКИ
def send_email(message):
    sender = "your_email@gmail.com"
    password = "your_app_password"
    receiver = "your_email@gmail.com"

    msg = MIMEText(message)
    msg["Subject"] = "⚠️ Критичне відхилення"
    msg["From"] = sender
    msg["To"] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)
        server.quit()
        print("Email sent")
    except Exception as e:
        print("Email error:", e)