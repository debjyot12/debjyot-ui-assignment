class CartPage:

    CART_URL = "https://sauce-demo.myshopify.com/cart"

    CART_ITEMS = "section#cart div.row:has(div.info)"
    CART_ITEM_NAME      = "div.info h3 a"
    CART_ITEM_PRICE     = "div.two.columns.price.desktop"
    REMOVE_BUTTON       = "div.one.column.remove.omega.desktop a"
    EMPTY_CART_MESSAGE  = "text=It appears that your cart is currently empty"

    def __init__(self, page):
        self.page = page

    def navigate_to_cart(self):
        self.page.goto(self.CART_URL)
        self.page.wait_for_load_state("domcontentloaded")

    def get_cart_item_count(self) -> int:
        return self.page.locator(self.CART_ITEMS).count()

    def get_cart_item_name(self) -> str:
        return self.page.locator(self.CART_ITEM_NAME).first.text_content().strip()

    def get_cart_item_price(self) -> str:
        return self.page.locator(self.CART_ITEM_PRICE).first.inner_text().strip()

    def remove_item(self):
        self.page.locator(self.REMOVE_BUTTON).first.click()
        self.page.wait_for_load_state("domcontentloaded")

    def is_cart_empty(self) -> bool:
        return self.page.locator(self.EMPTY_CART_MESSAGE).is_visible()