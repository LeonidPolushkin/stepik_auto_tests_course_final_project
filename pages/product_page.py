from .base_page import BasePage
from .locators import ProductPageLocators

class ProductPage(BasePage):
    def add_to_basket(self):
        add_to_basket_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_to_basket_button.click()

    def product_added_to_basket(self):
        product_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        product_in_basket = self.browser.find_element(*ProductPageLocators.PRODUCT_IN_BASKET).text

        assert product_name == product_in_basket, "Product name is not equal to product in basket"

    def basket_price_equals_product_price(self):
        product_price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
        basket_price = self.browser.find_element(*ProductPageLocators.BASKET_PRICE).text

        assert product_price == basket_price, "Product price is not equal to basket price"

    def should_not_be_success_message(self, timeout=4):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE, timeout=timeout), \
            "Should be no success message, but there is"


    def should_disappear_success_message(self, timeout=4):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE, timeout=timeout), \
            "Success message did not disappear"


