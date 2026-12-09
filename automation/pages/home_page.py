from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def open(self):
        self.page.goto(self.base_url)

    def search(self, keyword: str):
        self.page.locator("#small-searchterms").fill(keyword)
        self.page.locator("input.button-1.search-box-button").click()
