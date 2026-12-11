from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_successful_login():

    # Chrome tarayıcısını başlat
    driver = webdriver.Chrome()

    try:
        # Test uygulamasını aç
        driver.get("http://127.0.0.1:5001/")

        # Kullanıcı adı alanını bul ve doldur
        username = driver.find_element(By.ID, "username")
        username.send_keys("testuser")

        # Şifre alanını bul ve doldur
        password = driver.find_element(By.ID, "password")
        password.send_keys("12345")

        # Giriş butonuna tıkla
        login_button = driver.find_element(
            By.XPATH, "//button[@type='submit']"
        )
        login_button.click()

        # Başarı mesajını bekle
        message = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "login-message")
            )
        )

        # Sonucu doğrula
        assert message.text == "Giriş başarılı!"

    finally:
        # Test bitince tarayıcıyı kapat
        driver.quit()