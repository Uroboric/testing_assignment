from selenium.webdriver.remote.webelement import WebElement
from pages.base_page import BasePage


class FirstTaskNavigation(BasePage):
    """IPhone prices"""

    def get_price_from_site(self, element) -> WebElement:
        return self.element_is_visible(element)
