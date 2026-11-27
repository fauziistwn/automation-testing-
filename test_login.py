import os
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
TEST_USER = os.getenv("TEST_USER", "standard_user")
TEST_PASS = os.getenv("TEST_PASS", "secret_sauce")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

@pytest.fixture
def driver():
    chrome_options = Options()

    # Deteksi otomatis executable Brave atau Chrome
    brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

    if os.path.exists(brave_path):
        chrome_options.binary_location = brave_path
    elif os.path.exists(chrome_path):
        chrome_options.binary_location = chrome_path

    if HEADLESS:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    web_driver = webdriver.Chrome(service=service, options=chrome_options)
    web_driver.implicitly_wait(5)

    yield web_driver
    web_driver.quit()

def test_login_success(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "user-name").send_keys(TEST_USER)
    driver.find_element(By.ID, "password").send_keys(TEST_PASS)
    driver.find_element(By.ID, "login-button").click()

    # PERBAIKAN: Gunakan presence_of_element_located
    title_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "title"))
    )
    assert title_element.text.upper() == "PRODUCTS", f"Login Gagal, Halaman: {title_element.text}"