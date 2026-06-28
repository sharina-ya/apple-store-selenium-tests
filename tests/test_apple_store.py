import pytest
from pages.checkout_page import CheckoutPage
from utils.driver_setup import init_driver

@pytest.fixture(scope="session")
def browser():
    driver = init_driver()
    yield driver
    driver.quit()

def test_checkout_flow(browser):
    """
    Проверка оформления заказа.
    """
    checkout = CheckoutPage(browser)
    checkout.navigate_to_checkout()

    # Проверка отображения цены
    total_price = checkout.verify_total_price()
    assert total_price > 0, f"Поле Total Price пустое или содержит неверные данные."

    # Проверка кнопки подтверждения
    checkout.confirm_order()

    # Проверка сообщения об ошибке (гипотетический сценарий)
    error_message = checkout.check_error_message()
    assert "Ошибка" in error_message, "Не обнаружено сообщение об ошибке."