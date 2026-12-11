import pytest

from playwright.sync_api import sync_playwright


@pytest.mark.parametrize(
    "fault_mode",
    [
        "missing_login_button",
        "incorrect_redirect",
        "session_failure"
    ]
)
def test_fault_detection_additional(fault_mode):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(
                f"http://127.0.0.1:5001/?fault_mode={fault_mode}"
            )

            if fault_mode == "missing_login_button":

                button_count = page.locator(
                    "button[type='submit']"
                ).count()

                assert button_count == 0, (
                    "Giriş butonunun eksik olduğu hata tespit edilemedi!"
                )

            else:
                page.locator("#username").fill("testuser")
                page.locator("#password").fill("12345")
                page.locator("button[type='submit']").click()

                if fault_mode == "incorrect_redirect":

                    page.locator("#wrong-dashboard").wait_for(
                        state="visible"
                    )

                    assert page.url.endswith("/wrong-dashboard")

                elif fault_mode == "session_failure":

                    message = page.locator("#login-message")
                    message.wait_for(state="visible")

                    assert message.inner_text() == "Oturum oluşturulamadı!"
                    assert message.get_attribute("data-status") == "session_failure"

            print(f"\nPlaywright - Tespit edilen hata: {fault_mode}")

        finally:
            browser.close()
