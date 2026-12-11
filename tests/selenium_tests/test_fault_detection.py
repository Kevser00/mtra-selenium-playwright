
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "fault_mode",
    [
        "password_bypass",
        "wrong_error_message"
    ]
)
def test_fault_detection(fault_mode):

    driver = webdriver.Chrome()

    try:
        # Uygulamayı aç
        driver.get("http://127.0.0.1:5001/")

        # Hata senaryosunu gizli alana yerleştir
        driver.execute_script(
            "document.getElementById('fault_mode').value = arguments[0];",
            fault_mode
        )

        # Yanlış şifre gir
        driver.find_element(
            By.ID, "username"
        ).send_keys("testuser")

        driver.find_element(
            By.ID, "password"
        ).send_keys("11111")

        # Formu gönder
        driver.find_element(
            By.XPATH, "//button[@type='submit']"
        ).click()

        # Sonucu bekle
        message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "login-message")
            )
        )

        actual_message = message.text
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
        driver.quit()
