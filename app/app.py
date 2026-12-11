from flask import Flask, render_template, request, redirect, session
import time

app = Flask(__name__)
app.secret_key = "mtra-experiment-key"


@app.route("/")
def home():
    fault_mode = request.args.get("fault_mode", "")
    return render_template(
        "index.html",
        fault_mode=fault_mode
    )


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    fault_mode = request.form.get("fault_mode", "")
    resilience_mode = request.form.get("resilience_mode", "")
    attempt = request.form.get("attempt", "1")

    # Kontrollü gecikme senaryoları
    delay_value = request.form.get("delay_seconds", "0")

    allowed_delays = {
        "0": 0,
        "2": 2,
        "5": 5,
        "8": 8,
        "12": 12
    }

    delay_seconds = allowed_delays.get(delay_value, 0)

    if delay_seconds > 0:
        time.sleep(delay_seconds)

    # HTTP 500 senaryosu
    if resilience_mode == "http_500":
        return "Internal Server Error", 500

    # Geçici erişilemezlik: ilk istek 503, ikinci istek başarılı
    if resilience_mode == "temporary_unavailability" and attempt == "1":
        return "Service Temporarily Unavailable", 503

    # Eski hata: şifre kontrolünün devre dışı kalması
    if fault_mode == "password_bypass" and username == "testuser":
        message = "Giriş başarılı!"
        status = "success"

    # Eski hata: yanlış şifreye başarı mesajı verilmesi
    elif (
        fault_mode == "wrong_error_message"
        and username == "testuser"
    ):
        message = "Giriş başarılı!"
        status = "wrong_password"

    # Yeni hata: yanlış adrese yönlendirme
    elif (
        fault_mode == "incorrect_redirect"
        and username == "testuser"
        and password == "12345"
    ):
        return redirect("/wrong-dashboard")

    # Normal başarılı giriş
    elif username == "testuser" and password == "12345":

        # Yeni hata: oturum oluşturulmaması
        if fault_mode != "session_failure":
            session["user"] = username

        return redirect("/dashboard")

    elif username == "testuser":
        message = "Şifre hatalı!"
        status = "wrong_password"

    else:
        message = "Kullanıcı adı hatalı!"
        status = "wrong_username"

    return render_template(
        "index.html",
        message=message,
        status=status,
        fault_mode=fault_mode
    )


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return render_template(
            "index.html",
            message="Oturum oluşturulamadı!",
            status="session_failure"
        )

    return "<h1 id='dashboard'>Hoş geldiniz!</h1>"


@app.route("/wrong-dashboard")
def wrong_dashboard():
    return "<h1 id='wrong-dashboard'>Yanlış yönlendirme!</h1>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
