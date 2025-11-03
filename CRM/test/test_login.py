import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC  # Import EC
import time
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver


def test_odoo_login(driver):
    driver.get("https://sritam-ysk.odoo.com/web/login?redirect=%2Fodoo%3F")

    wait = WebDriverWait(driver, 10)

    # Wait for email field to be visible and enter email
    email_input = wait.until(EC.visibility_of_element_located((By.NAME, "login")))
    email_input.clear()
    email_input.send_keys("sritam9876chauhan@gmail.com")

    # Wait for password field to be visible and enter password
    password_input = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
    password_input.clear()
    password_input.send_keys("Sritam#12345")  # Replace with actual password

    # Wait for and click the login button
    login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Log in')]")))
    login_button.click()
    time.sleep(7)
    # Assertion: Check if redirected to a URL containing "/web"
    wait.until(EC.url_contains("/web"))
    assert "/web" in driver.current_url