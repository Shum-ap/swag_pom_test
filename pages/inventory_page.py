from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    BACKPACK_ADD = (By.ID, "add-to-cart-sauce-labs-backpack")
    BACKPACK_REMOVE = (By.ID, "remove-sauce-labs-backpack")

    BOLT_ADD = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    BOLT_REMOVE = (By.ID, "remove-sauce-labs-bolt-t-shirt")

    ONESIE_ADD = (By.ID, "add-to-cart-sauce-labs-onesie")
    ONESIE_REMOVE = (By.ID, "remove-sauce-labs-onesie")

    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def safe_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
        except Exception as e:
            print(f"Обычный клик не сработал, пробуем JS | Ошибка: {e}")
            self.driver.execute_script("arguments[0].click();", element)

    def add_backpack(self):
        print("Кликаем по Add to cart (рюкзак)")
        self.safe_click(self.BACKPACK_ADD)
        print("Ждём кнопку Remove")
        self.wait.until(EC.presence_of_element_located(self.BACKPACK_REMOVE))
        print("Backpack добавлен!")

    def add_bolt_tshirt(self):
        print("Кликаем на T-shirt")
        self.safe_click(self.BOLT_ADD)
        self.wait.until(EC.presence_of_element_located(self.BOLT_REMOVE))
        print("T-shirt добавлен")

    def add_onesie(self):
        print("Кликаем на Onesie")
        self.safe_click(self.ONESIE_ADD)
        self.wait.until(EC.presence_of_element_located(self.ONESIE_REMOVE))
        print("Onesie добавлен")

    def go_to_cart(self):
        print("Проверяем наличие бейджа корзины...")
        badge = self.wait.until(EC.visibility_of_element_located(self.CART_BADGE))
        print("Кол-во товаров в корзине:", badge.text)

        print("Кликаем по корзине")
        self.safe_click(self.CART_BUTTON)
        self.wait.until(EC.url_contains("cart.html"))
        print("Перешли в корзину")