import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "http://127.0.0.1:5001/"


@pytest.mark.parametrize(
    "scenario",
    ["delay_12", "http_500", "temporary_unavailability"]
)
def test_server_delay_additional(scenario):
    driver = webdriver.Chrome()

    try:
        driver.get(BASE_URL)

        if scenario == "delay_12":
            driver.execute_script(
                "document.getElementById('delay_seconds').value = '12';"
            )

        elif scenario == "http_500":
            driver.execute_script(
                "document.getElementById('resilience_mode').value = 'http_500';"
            )

        elif scenario == "temporary_unavailability":
            driver.execute_script("""
                document.getElementById('resilience_mode').value =
                    'temporary_unavailability';
                document.getElementById('attempt').value = '1';
            """)

        driver.find_element(By.ID, "username").send_keys("testuser")
        driver.find_element(By.ID, "password").send_keys("12345")
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        if scenario == "delay_12":
            dashboard = WebDriverWait(driver, 25).until(
                EC.visibility_of_element_located((By.ID, "dashboard"))
            )
            assert dashboard.text == "Hoş geldiniz!"

        elif scenario == "http_500":
            WebDriverWait(driver, 10).until(
                lambda d: "Internal Server Error"
                in d.page_source
            )

        elif scenario == "temporary_unavailability":
            WebDriverWait(driver, 10).until(
                lambda d: "Service Temporarily Unavailable"
                in d.page_source
            )

            # Kontrollü ikinci deneme
            driver.get(BASE_URL)

            driver.execute_script("""
                document.getElementById('resilience_mode').value =
                    'temporary_unavailability';
                document.getElementById('attempt').value = '2';
            """)

            driver.find_element(By.ID, "username").send_keys("testuser")
            driver.find_element(By.ID, "password").send_keys("12345")
            driver.find_element(By.XPATH, "//button[@type='submit']").click()

            dashboard = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "dashboard"))
            )
            assert dashboard.text == "Hoş geldiniz!"

        print(f"\nSelenium - {scenario}: Test başarılı")

    finally:
        driver.quit()
