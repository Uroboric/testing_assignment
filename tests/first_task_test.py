from selenium.webdriver.common.by import By

from pages.first_task_pages import FirstTaskNavigation


class TestPrices:

    def get_ispace_price(self, driver):
        price_locator = (By.CSS_SELECTOR, 'span.product-price_price-value')

        page = FirstTaskNavigation(
            driver,
            'https://ispace.kz/product/iphone-17-pro-max-256-gb-cosmic-orange-mfyn4hx-a'
        )
        page.open()

        price_text = page.get_price_from_site(price_locator).text
        return page.parse_price_to_int(price_text)

    def get_sulpak_price(self, driver):
        price_locator = (By.CSS_SELECTOR, '[class="product__price discounted-price"]')
        close_window = (By.CSS_SELECTOR, '[plerdy-tracking-id="75279794601"]')

        page = FirstTaskNavigation(
            driver,
            'https://www.sulpak.kz/g/smartfoniy-apple-iphone-17-pro-max-256gb-cosmic-orange-mfyn4hxa?srsltid=AfmBOooFqXWJ2cq8Gv3kzNgGy_V2-N5DYUW5kS2FdozRadPjcWH_-xzF'
        )
        page.open()

        page.element_is_visible(close_window, timeout=3).click()

        price_text = page.get_price_from_site(price_locator).text
        return page.parse_price_to_int(price_text)

    def get_itech_price(self, driver):
        price_locator = (By.CSS_SELECTOR, '.price-new')

        page = FirstTaskNavigation(
            driver,
            'https://itechh.kz/smartfon-apple-iphone-17-pro-max-256gb-cosmic-orange'
        )
        page.open()

        price_text = page.get_price_from_site(price_locator).text
        return page.parse_price_to_int(price_text)

    def test_compare_prices(self, driver):
        prices = [
            (
                "iSpace",
                self.get_ispace_price(driver),
                "https://ispace.kz/product/iphone-17-pro-max-256-gb-cosmic-orange-mfyn4hx-a"
            ),
            (
                "Sulpak",
                self.get_sulpak_price(driver),
                "https://www.sulpak.kz/g/smartfoniy-apple-iphone-17-pro-max-256gb-cosmic-orange-mfyn4hxa?srsltid=AfmBOooFqXWJ2cq8Gv3kzNgGy_V2-N5DYUW5kS2FdozRadPjcWH_-xzF"
            ),
            (
                "iTech",
                self.get_itech_price(driver),
                "https://itechh.kz/smartfon-apple-iphone-17-pro-max-256gb-cosmic-orange"
            ),
        ]

        cheapest = min(prices, key=lambda item: item[1])
        most_expensive = max(prices, key=lambda item: item[1])
        average_price = sum(item[1] for item in prices) / len(prices)

        print("\nPrice report:")
        print(f"Cheapest phone: {cheapest[0]} — {cheapest[1]} ₸")
        print(f"Link: {cheapest[2]}")

        print(f"Most expensive phone: {most_expensive[0]} — {most_expensive[1]} ₸")
        print(f"Link: {most_expensive[2]}")

        print(f"Average price: {round(average_price)} ₸")
