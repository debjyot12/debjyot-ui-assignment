# Debjyot — UI Automation Assignment
**Target:** https://sauce-demo.myshopify.com/  
**Stack:** Python 3 + Playwright + pytest

---

## Project Structure

```
debjyot-ui-assignment/
    ui_tests/
        pages/
            __init__.py
            home_page.py       # Page Object: homepage navigation
            product_page.py    # Page Object: product detail + add to cart
            cart_page.py       # Page Object: cart assertions + remove item
        tests/
            __init__.py
            test_cart_flow.py  # pytest test file (2 test scenarios)
        conftest.py            # Browser fixture (setup + teardown)
    requirements.txt
    README.md
```

---

## Environment Setup

### Prerequisites
- Python 3.8 or higher
- pip

### Steps

**1. Clone or unzip the project**
```bash
cd debjyot-ui-assignment
```

**2. (Recommended) Create a virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install Python dependencies**
```bash
pip install -r requirements.txt
```

**4. Install Playwright browsers**
```bash
playwright install chromium
```

---

## How to Run the Tests

### Run all tests
```bash
pytest ui_tests/tests/test_cart_flow.py -v
```

### Run a specific test
```bash
# Add to cart test only
pytest ui_tests/tests/test_cart_flow.py::TestCartFlow::test_add_product_to_cart -v

# Remove from cart (bonus) test only
pytest ui_tests/tests/test_cart_flow.py::TestCartFlow::test_remove_product_from_cart -v
```

### Run headless (no visible browser window)
Open `ui_tests/conftest.py` and change:
```python
browser = playwright.chromium.launch(headless=False)
# to
browser = playwright.chromium.launch(headless=True)
```

---

## Test Scenarios

| # | Test Name | Description |
|---|-----------|-------------|
| 1 | `test_add_product_to_cart` | Navigates homepage → clicks Grey Jacket → adds to cart → asserts item count, name, and price in cart |
| 2 | `test_remove_product_from_cart` *(Bonus)* | Adds product to cart → removes it → asserts cart is empty |

### Assertions Made
- Cart contains exactly **1 item** after adding
- Product name in cart matches **"Grey jacket"**
- Price in cart matches **£55.00**
- Cart shows **empty message** after removal

---

## Assumptions Made

- The target website (https://sauce-demo.myshopify.com/) is publicly accessible and does not require login
- The **Grey Jacket** product (£55.00) is always available on the homepage
- The site uses standard Shopify Classic theme selectors (`tr.cart-row`, `input[name='add']`, etc.)
- Tests are run with an internet connection
- No authentication or cookie consent popups interfere with the flow

---

## Challenges Faced

- **No stable `id` attributes on product cards** — Used `href`-based attribute selectors (`a[href*='grey-jacket']`) which are more readable and resilient than XPath
- **Add to Cart redirects automatically** — Shopify redirects to the cart after clicking Add to Cart; navigating explicitly to `/cart` ensures a stable state for assertions
- **Duplicate anchor tags** — The homepage renders product links multiple times (image + text); used `.first` to target the first match reliably
- **Remove button** — Shopify Classic theme does not have a standard "Remove" button; instead uses a `/cart/change` link that sets quantity to 0

---

## What I Would Improve With More Time

- **Parametrize tests** — Run the same flow across all 3 products (Grey Jacket, Noir Jacket, Striped Top) using `@pytest.mark.parametrize`
- **Add pytest-html reporting** — Generate an HTML report after each run for better visibility
- **Add GitHub Actions CI** — Run tests automatically on every push using a `.github/workflows/tests.yml` pipeline
- **Cross-browser testing** — Currently Chromium only; extend to Firefox and WebKit using Playwright's multi-browser support
- **Screenshot on failure** — Attach a screenshot automatically when a test fails (using pytest hooks in `conftest.py`)
- **Environment config file** — Move BASE_URL and product constants into a `config.py` or `.env` file for easier maintenance

---

## Test Design Decisions

- **Page Object Model (POM)** — Each page has its own class with locators and actions defined. This keeps the test file clean and makes the code easy to maintain if selectors change.
- **Named constants** — `EXPECTED_PRODUCT_NAME` and `EXPECTED_PRODUCT_PRICE` are defined at the top of the test file. Changing the product under test requires editing one place only.
- **Descriptive assertion messages** — Every `assert` includes a failure message so pytest output is immediately actionable without digging through logs.
- **Test isolation** — Each test launches a fresh browser via `conftest.py` fixture. No shared state between tests.
- **Minimal over-engineering** — No base page class, no config files, no external data files. Simple, readable, and easy to run on a fresh machine.
