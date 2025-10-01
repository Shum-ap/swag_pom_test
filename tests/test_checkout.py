# tests/test_checkout.py
from swag_pom_test.pages.login_page import LoginPage
from swag_pom_test.pages.inventory_page import InventoryPage
from swag_pom_test.pages.cart_page import CartPage
from swag_pom_test.pages.checkout_page import CheckoutPage
from swag_pom_test.pages.checkout_overview_page import CheckoutOverviewPage


def test_checkout_total(driver):
    # 1. Открыть сайт и авторизоваться
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    # 2. Добавить товары в корзину
    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack()
    inventory_page.add_bolt_tshirt()
    inventory_page.add_onesie()
    inventory_page.go_to_cart()

    # 3. Перейти к оформлению
    cart_page = CartPage(driver)
    cart_page.checkout()

    # 4. Заполнить форму
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Alex", "Petrov", "12345")

    # 5. Получить итоговую сумму
    overview_page = CheckoutOverviewPage(driver)
    total = overview_page.get_total()
    print(f"Итоговая сумма на странице: {total}")

    # 6. Проверить сумму
    assert total == "Total: $58.29"