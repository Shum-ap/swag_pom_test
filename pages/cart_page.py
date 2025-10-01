# pages/cart_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def safe_click(self, locator):
        """Надёжный клик: прокрутка + ожидание + fallback на JS"""
        element = self.wait.until(EC.presence_of_element_located(locator))
        # Прокручиваем элемент в центр видимой области
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            print(f"Клик выполнен по {locator}")
        except Exception as e:
            print(f"Обычный клик не сработал, пробуем JS | Ошибка: {e}")
            self.driver.execute_script("arguments[0].click();", element)
            print(f"JS-клик выполнен по {locator}")

    def wait_cart_loaded(self):
        """Ждём, пока корзина прогрузится"""
        print("Ждём загрузку корзины...")
        self.wait.until(EC.presence_of_all_elements_located(self.CART_ITEMS))
        print("Корзина загружена")

    def checkout(self):
        """Переход к оформлению заказа"""
        print("Ищем кнопку Checkout...")
        self.safe_click(self.CHECKOUT_BUTTON)
        self.wait.until(EC.url_contains("checkout-step-one.html"))
        print("Перешли на страницу Checkout:", self.driver.current_url)

    def continue_shopping(self):
        """Возврат в каталог"""
        print("Ищем кнопку Continue Shopping...")
        self.safe_click(self.CONTINUE_SHOPPING)
        self.wait.until(EC.url_contains("inventory.html"))
        print("Вернулись в каталог:", self.driver.current_url)

    def get_cart_items(self):
        """Возвращает список элементов товаров"""
        print("Получаем список товаров из корзины...")
        items = self.driver.find_elements(*self.CART_ITEMS)
        print(f"В корзине {len(items)} товаров")
        return items

    def get_cart_count(self):
        """Считывает бейдж с количеством товаров"""
        try:
            badge = self.wait.until(EC.visibility_of_element_located(self.CART_BADGE))
            count = int(badge.text)
            print(f"В бейдже корзины отображается: {count}")
            return count
        except:
            print("Бейдж корзины не найден, корзина пустая")
            return 0