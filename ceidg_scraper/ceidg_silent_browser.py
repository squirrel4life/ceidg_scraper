from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class SilentBrowser:
    def __init__(self, headless=False):
        self.driver = None
        self.headless = headless

    def __enter__(self):
        chrome_options = Options()
        if self.headless:
            chrome_options.add_argument("--headless=new")  # nowy tryb headless w Chrome
            chrome_options.add_argument("--disable-gpu")  # często wymagane
            chrome_options.add_argument("--no-sandbox")   # dla środowisk serwerowych
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                            "AppleWebKit/537.36 (KHTML, like Gecko) "
                            "Chrome/120.0.0.0 Safari/537.36")            

        self.driver = webdriver.Chrome(options=chrome_options)
        return self.driver

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.driver:
            self.driver.quit()
        return False




