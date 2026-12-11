
import pytest

from playwright.sync_api import sync_playwright


@pytest.mark.parametrize(
    "delay_seconds",
    [2, 5, 8]
)
def test_server_delay(delay_seconds):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto("http://127.0.0.1:5001/")

            # Sunucu gecikmesini ayarla
            page.locator("#delay_seconds").evaluate(
                "(element, value) => element.value = value",
                str(delay_seconds)
            )

            # Giriş bilgilerini doldur
            page.locator("#username").fill("testuser")
            page.locator("#password").fill("12345")

            # Formu gönder
            page.locator("button[type='submit']").click()

            # En fazla 10 saniye sonuç bekle
            message = page.locator("#login-message")
            message.wait_for(
                state="visible",
                timeout=10000
            )

            assert message.inner_text() == "Giriş başarılı!"

            print(
                f"\nPlaywright - {delay_seconds} saniye gecikme: "
                "Test başarılı"
            )

        finally:
            browser.close()
