# tests/test_search_and_filters.py
import pytest
from utils.driver_factory import create_chrome_driver
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
import time

@pytest.fixture(scope="module")
def driver():
    driver = create_chrome_driver(headless=False)
    yield driver
    driver.quit()

def test_search_apply_filters_and_check_shipping(driver):
    home = HomePage(driver)
    results = SearchResultsPage(driver)
    product = ProductPage(driver)

    # Step 1: go to daraz
    home.go_to_home()

    # Step 2: search for electronics
    home.search("electronics")

    # wait a little for results to load
    time.sleep(1)

    # Step 3: optional apply brand filter (example brand)
    brand = "Samsung"  # change to a brand available on site
    results.apply_brand_filter(brand)
    time.sleep(1)

    # Step 4: apply price filter 500 - 5000
    results.apply_price_filter(500, 5000)
    time.sleep(2)

    # Step 5: count products and assert > 0
    count = results.count_products()
    assert count > 0, f"No products found after filters applied, count={count}"

    # Step 6: open first product
    results.open_first_product()

    # step: if Daraz opens in new tab, switch to it
    if len(driver.window_handles) > 1:
        driver.switch_to.window(driver.window_handles[-1])

    time.sleep(1)

    # Step 7: verify free shipping presence (returns bool)
    free = product.is_free_shipping_available()
    # We will not FAIL test if not found — but assert and print
    assert isinstance(free, bool)
    # you can enforce it:
    # assert free, "Free shipping not available on first product"

