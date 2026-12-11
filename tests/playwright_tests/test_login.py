
from playwright.sync_api import sync_playwright


def test_successful_login():

    with sync_playwright() as p:

        # Chromium tarayıcısını başlat
        browser = p.chromium.launch(headless=False)

        # Yeni tarayıcı sayfası oluştur
        page = browser.new_page()

        try:
            # Test uygulamasını aç
            page.goto("http://127.0.0.1:5001/")

            # Kullanıcı adı alanını doldur
            page.locator("#username").fill("testuser")

            # Şifre alanını doldur
            page.locator("#password").fill("12345")

            # Giriş butonuna tıkla
            page.locator("button[type='submit']").click()

            # Başarı mesajını bekle
            message = page.locator("#login-message")
            message.wait_for(state="visible")

            # Sonucu doğrula
            assert message.inner_text() == "Giriş başarılı!"

        finally:
            # Tarayıcıyı kapat
            browser.close()
