# Selenium Python Ecommerce Test

This project automates a simple ecommerce user journey with Selenium and pytest:

1. Visit the store home page
2. Sign in as a test user
3. Click a specific product
4. View the product detail page
5. Add the product to the cart
6. Go to the cart page
7. Go to the checkout page

The sample test uses [SauceDemo](https://www.saucedemo.com/), a public demo ecommerce site designed for UI automation practice.

## Project Structure

```text
.
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── inventory_page.py
│   ├── login_page.py
│   └── product_page.py
├── tests/
│   ├── conftest.py
│   └── test_ecommerce_checkout_flow.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the test:

```bash
pytest
```

Run in headed browser mode:

```bash
HEADLESS=false pytest
```

Run slowly for a live presentation:

```bash
HEADLESS=false pytest
```

This project pauses 5 seconds after each browser action by default. To make it faster, set `DEMO_DELAY=0`.

Run with a different product:

```bash
PRODUCT_NAME="Sauce Labs Fleece Jacket" pytest
```

## Useful Environment Variables

| Variable | Default | Description |
| --- | --- | --- |
| `BASE_URL` | `https://www.saucedemo.com/` | Ecommerce site URL |
| `BROWSER` | `firefox` | Browser to run: `chrome`, `firefox`, or `edge` |
| `HEADLESS` | `true` | Set to `false` to watch the browser |
| `DEMO_DELAY` | `5` | Seconds to pause after each browser action |
| `PRODUCT_NAME` | `Sauce Labs Backpack` | Product selected by the test |
| `SAUCE_USERNAME` | `standard_user` | SauceDemo username |
| `SAUCE_PASSWORD` | `secret_sauce` | SauceDemo password |

Selenium Manager is included with Selenium 4, so you normally do not need to manually install a driver.

On this machine, plain `pytest` uses Firefox by default because the installed ChromeDriver is older than the installed Chrome browser. To run Chrome, first update or remove `/opt/homebrew/bin/chromedriver`, then run:

```bash
pytest --browser chrome
```
