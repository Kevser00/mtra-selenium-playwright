
import pytest

from playwright.sync_api import sync_playwright


@pytest.mark.parametrize(
    "username, password, expected_status, expected_message",
    [
        (
            "testuser",
            "11111",
            "wrong_password",
            "Şifre hatalı!"
        ),
        (
            "yanlisuser",
            "12345",
            "wrong_username",
            "Kullanıcı adı hatalı!"
        ),
    ],
)
def test_login_error_detection(
    username,
    password,
    expected_status,
    expected_message
):
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto("http://127.0.0.1:5000/")

            page.locator("#username").fill(username)
            page.locator("#password").fill(password)

            page.locator("button[type='submit']").click()

            message = page.locator("#login-message")
            message.wait_for(state="visible")

            assert message.inner_text() == expected_message
            assert message.get_attribute("data-status") == expected_status

        finally:
            browser.close()
