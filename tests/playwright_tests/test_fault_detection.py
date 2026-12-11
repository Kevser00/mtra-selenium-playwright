
import pytest

from playwright.sync_api import sync_playwright


@pytest.mark.parametrize(
    "fault_mode",
    [
        "password_bypass",
        "wrong_error_message"
    ]
)
def test_fault_detection(fault_mode):

    with sync_playwright() as p:

        # Chromium tarayıcısını başlat
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        try:
            # Uygulamayı aç
            page.goto("http://127.0.0.1:5001/")

            # Hata senaryosunu gizli alana yerleştir
            page.locator("#fault_mode").evaluate(
                "(element, value) => element.value = value",
                fault_mode
            )

            # Yanlış giriş bilgilerini doldur
            page.locator("#username").fill("testuser")
            page.locator("#password").fill("11111")

            # Formu gönder
            page.locator("button[type='submit']").click()

            # Sonucu bekle
            message = page.locator("#login-message")
            message.wait_for(state="visible")

            actual_message = message.inner_text()
            actual_status = message.get_attribute("data-status")

            # Normal uygulamada beklenen doğru sonuç
            expected_message = "Şifre hatalı!"
            expected_status = "wrong_password"

            # Gerçek sonuç ile beklenen sonucu karşılaştır
            fault_detected = (
                actual_message != expected_message
                or actual_status != expected_status
            )

            assert fault_detected, (
                f"{fault_mode} hatası tespit edilemedi!"
            )

            print(f"\nTespit edilen hata: {fault_mode}")
            print(f"Gerçek mesaj: {actual_message}")
            print(f"Gerçek durum: {actual_status}")

        finally:
            browser.close()
