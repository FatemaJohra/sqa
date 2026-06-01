import os

import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "firefox"),
        choices=("chrome", "firefox", "edge"),
        help="Browser to run tests with.",
    )


@pytest.fixture
def base_url():
    return os.getenv("BASE_URL", "https://www.saucedemo.com/")


@pytest.fixture
def product_name():
    return os.getenv("PRODUCT_NAME", "Sauce Labs Backpack")


@pytest.fixture
def credentials():
    return {
        "username": os.getenv("SAUCE_USERNAME", "standard_user"),
        "password": os.getenv("SAUCE_PASSWORD", "secret_sauce"),
    }


@pytest.fixture
def checkout_customer():
    return {
        "first_name": os.getenv("CHECKOUT_FIRST_NAME", "Test"),
        "last_name": os.getenv("CHECKOUT_LAST_NAME", "Buyer"),
        "postal_code": os.getenv("CHECKOUT_POSTAL_CODE", "1010"),
    }


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        driver = webdriver.Chrome(options=options)
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1440, 1000)
    else:
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        driver = webdriver.Edge(options=options)

    driver.implicitly_wait(0)
    yield driver
    driver.quit()
