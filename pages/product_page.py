# pages/product_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProductPage(BasePage):
    # locator examples
    FREE_SHIPPING_TEXT = (By.XPATH, "//*[contains(text(),'Free Shipping') or contains(text(),'Free Delivery') or contains(text(),'free shipping')]")
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1")
    # some sites show shipping as badge/label; adjust accordingly

    def is_free_shipping_available(self):
        return self.is_visible(self.FREE_SHIPPING_TEXT)

    def get_product_title(self):
        return self.get_text(self.PRODUCT_TITLE)
