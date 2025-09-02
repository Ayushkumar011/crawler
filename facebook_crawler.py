from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import os
import shutil

def search_facebook(query):
    """
    Searches Facebook Marketplace for a given query.
    This function will open a browser window for the user to log in.
    """
    url = "https://www.facebook.com"
    user_data_dir = os.path.join(os.getcwd(), f"chrome-user-data-{int(time.time())}")

    if os.path.exists(user_data_dir):
        shutil.rmtree(user_data_dir)
    os.makedirs(user_data_dir)

    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={user_data_dir}")
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--remote-debugging-port=9222')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-setuid-sandbox')
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    products = []

    try:
        driver.get(url)

        input("A browser window has been opened. Please log in to Facebook in that window, navigate to the marketplace, search for your query, and then press Enter here to continue...")

        time.sleep(5)

        soup = BeautifulSoup(driver.page_source, 'html.parser')

        with open("facebook_selenium_output_after_login.html", "w", encoding="utf-8") as f:
            f.write(str(soup.prettify()))

    finally:
        driver.quit()

    return products

if __name__ == '__main__':
    search_facebook('laptop')
