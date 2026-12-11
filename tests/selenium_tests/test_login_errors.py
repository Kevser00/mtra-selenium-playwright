
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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
    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5000/")

        driver.find_element(By.ID, "username").send_keys(username)
        driver.find_element(By.ID, "password").send_keys(password)

        driver.find_element(
            By.XPATH, "//button[@type='submit']"
        ).click()

        message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "login-message")
            )
        )

        assert message.text == expected_message
        assert message.get_attribute("data-status") == expected_status

    finally:
        driver.quit()
