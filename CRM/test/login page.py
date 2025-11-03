from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Set up the WebDriver (update the path as needed)
driver = webdriver.Chrome()  # If chromedriver is in PATH

# Open the SuiteCRM demo login page
driver.get("https://demo.suiteondemand.com/index.php?action=Login&module=Users&login_module=Users&login_action=Logout")

# Wait for the page to load
time.sleep(7)

# Find username and password input fields
username_input = driver.find_element(By.NAME, "user_name")  # Confirm the 'name' attribute in browser (likely 'user_name')
password_input = driver.find_element(By.NAME, "user_password")  # Confirm the 'name' attribute (likely 'user_password')

# Enter credentials
username_input.clear()
username_input.send_keys("will")  # demo credentials
password_input.clear()
password_input.send_keys("will")

# Find and click the login button
login_button = driver.find_element(By.ID, "login_button")  # Confirm ID or use another selector if needed
login_button.click()

# Optionally, wait to observe the logged-in page
time.sleep(7)

# Close the browser
driver.quit()
