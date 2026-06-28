from .base import BasePage

class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = ("css selector", ".add-to-cart-btn")
    PRICE_LABEL = ("xpath", "//span[@class='price-tag']")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def get_price(self):
        price_text = self.find_element(self.PRICE_LABEL).text
        return float(price_text.split()[0])