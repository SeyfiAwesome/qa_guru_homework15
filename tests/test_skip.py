import pytest
from selene import have, be


def test_only_desktop(setup_browser):
    browser, device = setup_browser

    if device == "mobile":
        pytest.skip("Skip for mobile")

    browser.open("https://github.com")
    browser.all('a[href="/login"]').element_by(be.visible).click()
    browser.should(have.url_containing("login"))


def test_only_mobile(setup_browser):
    browser, device = setup_browser

    if device == "desktop":
        pytest.skip("Skip for desktop")

    browser.open("https://github.com")
    browser.all('a[href="/login"]').element_by(be.visible).click()
    browser.should(have.url_containing("login"))