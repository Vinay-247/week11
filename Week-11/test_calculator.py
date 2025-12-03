import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Fixture to initialize and quit the browser
@pytest.fixture
def driver():
    service = Service(r"F:\chromedriver-win32\chromedriver2\chromedriver.exe")
    #service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    yield driver
    driver.quit()


# Test function for calculator addition
def test_calculator_addition(driver):
    # Get full path of the local HTML file
    file_path = "file://" + os.path.abspath("index.html")
    
    # Open the calculator page
    driver.get(file_path)
    driver.maximize_window()
    
    # Locate elements
    num1 = driver.find_element(By.ID, "num1")
    num2 = driver.find_element(By.ID, "num2")
    result = driver.find_element(By.ID, "result")
    button = driver.find_element(By.TAG_NAME, "button")
    
    # Clear and enter new values
    num1.clear()
    num1.send_keys("10")
    time.sleep(5)  # Simulate user pause
    num2.clear()
    time.sleep(5)  # Simulate user pause
    num2.send_keys("20")
    
    # Click the Calculate button
    button.click()
    time.sleep(1)  # Wait for JavaScript to update result
    
    # Verify the result
    assert result.text == "30", f"Test Failed! Expected 30 but got {result.text}"
    print("✅ Test Passed! Result is correct:", result.text)
