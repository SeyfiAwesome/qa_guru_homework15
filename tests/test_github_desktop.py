import pytest
from selene import have, be


@pytest.mark.desktop
def test_github_sign_in_desktop(browser_setup, browser_size):
    width, height = browser_size

    if width < 1000:
        pytest.skip("It is mobile size")

    browser_setup.open("https://github.com")

    browser_setup.all('a[href="/login"]').element_by(be.visible).click()

    browser_setup.should(have.url_containing("login"))


@pytest.mark.desktop
def test_github_title_desktop(browser_setup, browser_size):
    width, height = browser_size

    if width < 1000:
        pytest.skip("It is mobile size")

    browser_setup.open("https://github.com")

    browser_setup.should(have.title_containing("GitHub"))
