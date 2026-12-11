
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "delay_seconds",
    [2, 5, 8]
)
def test_server_delay(delay_seconds):

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5001/")

        # Sunucu gecikmesini ayarla
        driver.execute_script(
            """
            document.getElementById('delay_seconds').value = arguments[0];
            """,
            str(delay_seconds)
        )

        # Giriş bilgilerini doldur
        driver.find_element(
            By.ID, "username"
        ).send_keys("testuser")

        driver.find_element(
            By.ID, "password"
        ).send_keys("12345")

        # Formu gönder
        driver.find_element(
            By.XPATH, "//button[@type='submit']"
        ).click()

        # En fazla 10 saniye sonuç bekle
        message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "login-message")
            )
        )

        assert message.text == "Giriş başarılı!"

        print(
            f"\nSelenium - {delay_seconds} saniye gecikme: "
            "Test başarılı"
        )

    finally:
        driver.quit()
