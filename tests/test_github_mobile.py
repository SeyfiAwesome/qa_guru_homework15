from selene import have, be


def test_github_sign_in_mobile(mobile_browser):
    mobile_browser.open("https://github.com")

    mobile_browser.all('a[href="/login"]').element_by(be.visible).click()
    mobile_browser.should(have.url_containing("login"))


def test_github_title_mobile(mobile_browser):
    mobile_browser.open("https://github.com")

    mobile_browser.should(have.title_containing("GitHub"))