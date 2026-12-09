from playwright.sync_api import Page, expect
from automation.pages.home_page import HomePage

def test_search_with_matching_keyword(page: Page, base_url: str):
    home = HomePage(page, base_url)
    home.open()
    home.search("Laptop")

    # A broad assertion is used to avoid depending on one specific product listing.
    expect(page.locator("body")).to_contain_text("Laptop")

def test_search_with_non_existing_keyword(page: Page, base_url: str):
    home = HomePage(page, base_url)
    home.open()
    home.search("XYZ123NonExisting")

    expect(page.locator("body")).to_contain_text(
        "No products were found that matched your criteria"
    )
