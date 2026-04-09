import pytest
from selene import browser
from selenium import webdriver

DESKTOP_SIZES = [
    (1920, 1080),
    (1366, 768),
]

MOBILE_SIZES = [
    (380, 812),
    (375, 667),
]


@pytest.fixture(params=DESKTOP_SIZES)
def desktop_browser(request):
    width, height = request.param

    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    driver.set_window_size(width, height)
    browser.config.driver = driver
    browser.config.timeout = 5

    yield browser

    browser.quit()


@pytest.fixture(params=MOBILE_SIZES)
def mobile_browser(request):
    width, height = request.param

    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    driver.set_window_size(width, height)
    browser.config.driver = driver
    browser.config.timeout = 5

    yield browser

    browser.quit()


@pytest.fixture(params=DESKTOP_SIZES + MOBILE_SIZES)
def setup_browser(request):
    width, height = request.param

    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    driver.set_window_size(width, height)
    browser.config.driver = driver
    browser.config.timeout = 5

    if width > 900:
        device = "desktop"
    else:
        device = "mobile"

    yield browser, device

    browser.quit()