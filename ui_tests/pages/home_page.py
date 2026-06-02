class HomePage:

    BASE_URL = "https://sauce-demo.myshopify.com/"

    # Selector for the "Grey jacket" product link on the homepage
    # Using text-based selector — more readable and resilient than XPath
    GREY_JACKET_LINK = "a[href*='grey-jacket']"

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(self.BASE_URL)
        self.page.wait_for_load_state("domcontentloaded")

    def click_grey_jacket(self):
        self.page.locator(self.GREY_JACKET_LINK).first.click()
        self.page.wait_for_load_state("domcontentloaded")
