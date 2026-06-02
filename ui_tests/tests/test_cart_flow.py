

from ui_tests.pages.home_page import HomePage
from ui_tests.pages.product_page import ProductPage
from ui_tests.pages.cart_page import CartPage

EXPECTED_PRODUCT_NAME = "Grey jacket"
EXPECTED_PRODUCT_PRICE = "£55.00"
EXPECTED_CART_ITEM_NAME = "Grey jacket - Grey jacket"


class TestCartFlow:
    """
    Scenario: User adds a product to the cart and verifies it is present.
    Steps:
        1. Open the homepage
        2. Click on the Grey Jacket product card
        3. Verify the product detail page loaded correctly
        4. Add the product to the cart
        5. Navigate to the cart page
        6. Assert: exactly 1 item in cart
        7. Assert: product name in cart matches expected
        8. Assert: product price in cart matches expected
    """
    def test_add_product_to_cart(self, page):

        home = HomePage(page)
        product = ProductPage(page)
        cart = CartPage(page)
        home.open()
        home.click_grey_jacket()

        actual_name = product.get_product_name()
        assert actual_name == EXPECTED_PRODUCT_NAME, (
            f"Expected product name '{EXPECTED_PRODUCT_NAME}', but got '{actual_name}'"
        )
        actual_price_on_product_page = product.get_product_price()
        assert EXPECTED_PRODUCT_PRICE in actual_price_on_product_page, (
            f"Expected price '{EXPECTED_PRODUCT_PRICE}' not found on product page. "
            f"Got: '{actual_price_on_product_page}'"
        )
        product.add_to_cart()
        cart.navigate_to_cart()
        item_count = cart.get_cart_item_count()
        assert item_count == 1, (
            f"Expected 1 item in cart, but found {item_count}"
        )
        cart_item_name = cart.get_cart_item_name()
        assert EXPECTED_CART_ITEM_NAME in cart_item_name, (
            f"Expected cart item '{EXPECTED_CART_ITEM_NAME}', but got '{cart_item_name}'"
        )
        cart_item_price = cart.get_cart_item_price()
        assert EXPECTED_PRODUCT_PRICE in cart_item_price, (
            f"Expected price '{EXPECTED_PRODUCT_PRICE}' in cart, but got '{cart_item_price}'"
        )

        """
        Scenario (Bonus): User removes a product from the cart and verifies the cart is empty.
        Steps:
            1. Open homepage → click product → add to cart (precondition setup)
            2. Navigate to cart
            3. Verify item is present (precondition check)
            4. Remove the item
            5. Assert: cart is now empty
        """
    def test_remove_product_from_cart(self, page):

        home = HomePage(page)
        product = ProductPage(page)
        cart = CartPage(page)
        home.open()
        home.click_grey_jacket()
        product.add_to_cart()
        cart.navigate_to_cart()
        assert cart.get_cart_item_count() == 1, "Precondition failed: cart should have 1 item before remove"

        cart.remove_item()
        assert cart.is_cart_empty(), "Expected cart to be empty after removing the item, but it is not"
