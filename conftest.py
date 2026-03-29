import pytest
from selene import browser
from selenium import webdriver

DESKTOP = (1920, 1080)
MOBILE = (380, 812)

def pytest_generate_tests(metafunc):
    if "browser_size" in metafunc.fixturenames:
        metafunc.parametrize(
            "browser_size",
            [DESKTOP, MOBILE],
            indirect=True
        )

@pytest.fixture
def browser_setup(browser_size):
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)

    browser.config.timeout = 5

    width, height = browser_size
    driver.set_window_size(width, height)

    browser.config.driver = driver

    yield browser

    browser.quit()

@pytest.fixture
def browser_size(request):
    return request.param

