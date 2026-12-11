
from flask import Flask, render_template, request
import time

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")
    password = request.form.get("password", "")
    fault_mode = request.form.get("fault_mode", "")

    # Kontrollü sunucu gecikmesi
    delay_value = request.form.get("delay_seconds", "0")

    allowed_delays = {
        "0": 0,
        "2": 2,
        "5": 5,
        "8": 8
    }

    delay_seconds = allowed_delays.get(delay_value, 0)

    if delay_seconds > 0:
        time.sleep(delay_seconds)

    # HATA 1: Şifre kontrolünün devre dışı kalması
    if fault_mode == "password_bypass" and username == "testuser":
        message = "Giriş başarılı!"
        status = "success"

    # Normal başarılı giriş
    elif username == "testuser" and password == "12345":
        message = "Giriş başarılı!"
        status = "success"

    # HATA 2: Yanlış şifreye başarı mesajı verilmesi
    elif (
        fault_mode == "wrong_error_message"
        and username == "testuser"
    ):
        message = "Giriş başarılı!"
        status = "wrong_password"

    # Normal yanlış şifre
    elif username == "testuser":
        message = "Şifre hatalı!"
        status = "wrong_password"

    # Normal yanlış kullanıcı adı
    else:
        message = "Kullanıcı adı hatalı!"
        status = "wrong_username"

    return render_template(
        "index.html",
        message=message,
        status=status
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
