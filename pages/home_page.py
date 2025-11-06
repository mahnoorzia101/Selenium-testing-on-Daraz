# pages/home_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    # locators - these might change; inspect Daraz site to verify
    SEARCH_INPUT = (By.NAME, "q")  # likely name or css; verify via Inspect
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    # alternative: (By.CSS_SELECTOR, "button.searchbox__button")

    def go_to_home(self):
        self.driver.get("https://www.daraz.pk/")

    def search(self, keyword):
        # ensure search input visible & type
        self.type(self.SEARCH_INPUT, keyword)
        # click search (sometimes pressing ENTER works)
        try:
            self.click(self.SEARCH_BUTTON)
        except:
            self.find(self.SEARCH_INPUT).submit()
