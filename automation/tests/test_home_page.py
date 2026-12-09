from playwright.sync_api import Page, expect
from automation.pages.home_page import HomePage

def test_home_page_loads(page: Page, base_url: str):
    home = HomePage(page, base_url)
    home.open()

    expect(page).to_have_url(base_url + "/")
    expect(page.locator("body")).to_contain_text("Welcome")
