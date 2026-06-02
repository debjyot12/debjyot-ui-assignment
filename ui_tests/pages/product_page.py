class ProductPage:

    PRODUCT_TITLE = "#product-form h1[itemprop='name']"
    PRODUCT_PRICE = "#product-price"
    ADD_TO_CART_BUTTON = "input#add"

    def __init__(self, page):
        self.page = page

    def get_product_name(self) -> str:
        self.page.wait_for_selector(self.PRODUCT_TITLE, timeout=15000)
        return self.page.locator(self.PRODUCT_TITLE).inner_text().strip()

    def get_product_price(self) -> str:
        self.page.wait_for_selector(self.PRODUCT_PRICE, timeout=15000)
        return self.page.locator(self.PRODUCT_PRICE).inner_text().strip()

    def add_to_cart(self):
        self.page.wait_for_selector(self.ADD_TO_CART_BUTTON, timeout=15000)
        self.page.locator(self.ADD_TO_CART_BUTTON).click()
        self.page.wait_for_selector("span#cart-target-desktop:has-text('1')", timeout=10000)