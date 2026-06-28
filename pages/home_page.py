from .base import BasePage

class HomePage(BasePage):
    SEARCH_INPUT = ("css selector", "#ac-globalnav-search-input")
    SEARCH_BUTTON = ("xpath", "//button[@data-test-id='search-button']")

    def enter_search_query(self, query):
        self.find_element(self.SEARCH_INPUT).send_keys(query)

    def submit_search(self):
        self.click(self.SEARCH_BUTTON)