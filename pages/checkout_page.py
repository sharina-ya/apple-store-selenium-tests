from .base import BasePage

class CheckoutPage(BasePage):
    """
    Страница оформления заказа.
    """

    # Локаторы для основных элементов
    TOTAL_PRICE_LOCATOR = ("css selector", ".total-price")
    CONFIRM_ORDER_BUTTON = ("xpath", "//button[@data-action='confirm-order']")
    ERROR_MESSAGE_LOCATOR = ("css selector", ".error-message")

    def verify_total_price(self):
        """
        Проверяет, что цена отображается корректно.
        """
        total_price_element = self.find_element(self.TOTAL_PRICE_LOCATOR)
        price_text = total_price_element.text
        try:
            price_value = float(price_text.split()[0])
        except ValueError:
            raise AssertionError("Не удалось преобразовать цену в число.")

        return price_value

    def confirm_order(self):
        """
        Завершает оформление заказа.
        """
        self.click(self.CONFIRM_ORDER_BUTTON)

    def check_error_message(self):
        """
        Проверяет, появилось ли сообщение об ошибке.
        """
        error_message = self.find_element(self.ERROR_MESSAGE_LOCATOR)
        return error_message.text

    def navigate_to_checkout(self):
        """
        Переход на страницу оформления.
        """
        self.open("https://apple.com/checkout")  # Гипотетический URL