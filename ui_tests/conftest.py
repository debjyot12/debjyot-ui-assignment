import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://sauce-demo.myshopify.com/cart/clear")
        page.wait_for_load_state("domcontentloaded")

        yield page

        context.close()
        browser.close()
