import pytest
from selene import have, be

@pytest.mark.mobile
def test_github_sign_in_mobile(browser_setup, browser_size):
    width, height = browser_size

    if width > 1000:
        pytest.skip("It is desktop size")

    browser_setup.open("https://github.com")

    browser_setup.all('a[href="/login"]').element_by(be.visible).click()

    browser_setup.should(have.url_containing("login"))


@pytest.mark.mobile
def test_github_title_mobile(browser_setup, browser_size):
    width, height = browser_size

    if width > 1000:
        pytest.skip("It is desktop size")

    browser_setup.open("https://github.com")

    browser_setup.should(have.title_containing("GitHub"))