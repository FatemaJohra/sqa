from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def test_user_can_add_specific_product_to_cart_and_open_checkout(
    driver,
    base_url,
    credentials,
    product_name,
    checkout_customer,
):
    login_page = LoginPage(driver).load(base_url)
    login_page.login(credentials["username"], credentials["password"])

    inventory_page = InventoryPage(driver)
    assert inventory_page.title() == "Products"

    inventory_page.open_product(product_name)

    product_page = ProductPage(driver)
    assert product_page.product_name() == product_name

    product_page.add_to_cart()
    assert product_page.cart_count() == "1"

    product_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.title() == "Your Cart"
    assert cart_page.has_product(product_name)

    cart_page.go_to_checkout()

    checkout_page = CheckoutPage(driver)
    assert checkout_page.title() == "Checkout: Your Information"

    checkout_page.enter_customer_details(
        checkout_customer["first_name"],
        checkout_customer["last_name"],
        checkout_customer["postal_code"],
    )
    assert checkout_page.title() == "Checkout: Overview"

    checkout_page.finish_order()
    assert checkout_page.confirmation_message() == "Thank you for your order!"
