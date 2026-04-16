from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class TestGoogleSearch:

    def test_search_artificial_intelligence(self, driver):
        page = BasePage(driver, "https://www.google.com")
        page.open()

        search_input = (By.NAME, "q")

        page.element_is_visible(search_input).send_keys("Artificial Intelligence")
        page.element_is_visible(search_input).send_keys(Keys.ENTER)
