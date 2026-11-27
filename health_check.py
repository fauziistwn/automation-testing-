import os
import requests
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")

def check_health():
    try:
        response = requests.get(BASE_URL, timeout=10)
        assert response.status_code == 200, f"Status code: {response.status_code}"
        print(f"[SUCCESS] Staging Environment ({BASE_URL}) AKTIF & Siap Uji (HTTP 200).")
    except Exception as err:
        print(f"[CRITICAL] Staging Environment DOWN / Tidak dapat diakses: {err}")
        exit(1)

if __name__ == "__main__":
    check_health()