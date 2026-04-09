from selene import have, be


def test_github_sign_in_desktop(desktop_browser):
    desktop_browser.open("https://github.com")

    desktop_browser.all('a[href="/login"]').element_by(be.visible).click()
    desktop_browser.should(have.url_containing("login"))


def test_github_title_desktop(desktop_browser):
    desktop_browser.open("https://github.com")

    desktop_browser.should(have.title_containing("GitHub"))