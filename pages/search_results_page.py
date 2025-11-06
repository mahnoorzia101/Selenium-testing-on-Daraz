# pages/search_results_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.common.keys import Keys
import time

class SearchResultsPage(BasePage):
    # example locators — MUST inspect Daraz pages and update these if different
    PRODUCT_ITEMS = (By.CSS_SELECTOR, "div.c2prKC")  # card container on Daraz; verify
    PRODUCT_TITLE = (By.CSS_SELECTOR, "div.c16H9d")  # product title
    BRAND_FILTER_SEARCH = (By.CSS_SELECTOR, "input[type='search'][placeholder='Search brand']")  # sample
    PRICE_MIN_INPUT = (By.CSS_SELECTOR, "input[placeholder='Min']")  # sample
    PRICE_MAX_INPUT = (By.CSS_SELECTOR, "input[placeholder='Max']")  # sample
    APPLY_PRICE_BTN = (By.CSS_SELECTOR, "button[type='submit']")  # adjust

    FREE_SHIPPING_LABEL = (By.XPATH, "//*[contains(text(),'Free Shipping') or contains(text(),'free shipping')]")

    def count_products(self):
        # wait for product listing to appear and count
        try:
            elems = self.finds(self.PRODUCT_ITEMS)
            return len(elems)
        except:
            return 0

    def apply_brand_filter(self, brand_name):
        # open brand filter panel if collapsed
        # search brand in filter's search box then click the checkbox
        try:
            # adapt locator
            search_box = self.find(self.BRAND_FILTER_SEARCH)
            search_box.clear()
            search_box.send_keys(brand_name)
            search_box.send_keys(Keys.ENTER)
            # wait and click the brand checkbox - locator depends on page structure
            # example: label containing brand_name
            brand_checkbox = (By.XPATH, f"//label[contains(., '{brand_name}')]//input")
            self.click(brand_checkbox)
        except Exception as e:
            print("Brand filter failed:", e)

    def apply_price_filter(self, min_price, max_price):
        try:
            min_input = self.find(self.PRICE_MIN_INPUT)
            max_input = self.find(self.PRICE_MAX_INPUT)
            min_input.clear()
            min_input.send_keys(str(min_price))
            max_input.clear()
            max_input.send_keys(str(max_price))
            # click apply (some pages use a button)
            self.click(self.APPLY_PRICE_BTN)
            # sometimes wait a short while for results to refresh
            time.sleep(2)
        except Exception as e:
            print("Price filter failed:", e)

    def open_first_product(self):
        items = self.finds(self.PRODUCT_ITEMS)
        if len(items) == 0:
            raise Exception("No products to open")
        # click first item link/title
        try:
            items[0].click()
        except:
            # try clicking title inside
            title = items[0].find_element(*self.PRODUCT_TITLE)
            title.click()

