import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.parametrize(
    "fault_mode",
    [
        "missing_login_button",
        "incorrect_redirect",
        "session_failure"
    ]
)
def test_fault_detection_additional(fault_mode):

    driver = webdriver.Chrome()

    try:
        driver.get(
            f"http://127.0.0.1:5001/?fault_mode={fault_mode}"
        )

        if fault_mode == "missing_login_button":

            buttons = driver.find_elements(
                By.CSS_SELECTOR, "button[type='submit']"
            )

            assert len(buttons) == 0, (
                "Giriş butonunun eksik olduğu hata tespit edilemedi!"
            )

        else:
            driver.find_element(By.ID, "username").send_keys("testuser")
            driver.find_element(By.ID, "password").send_keys("12345")

            driver.find_element(
                By.CSS_SELECTOR, "button[type='submit']"
            ).click()

            if fault_mode == "incorrect_redirect":

                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located(
                        (By.ID, "wrong-dashboard")
                    )
                )

                assert driver.current_url.endswith("/wrong-dashboard")

            elif fault_mode == "session_failure":

                message = WebDriverWait(driver, 10).until(
                    EC.visibility_of_element_located(
                        (By.ID, "login-message")
                    )
                )

                assert message.text == "Oturum oluşturulamadı!"
                assert message.get_attribute("data-status") == "session_failure"

        print(f"\nSelenium - Tespit edilen hata: {fault_mode}")

    finally:
        driver.quit()
