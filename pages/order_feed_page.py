import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from locators.header_locators import HeaderLocators
from helpers.urls import FEED
from locators.main_page_locators import MainPageLocators

class OrderFeedPage(BasePage):

    @allure.step('Открыть ленту заказов')
    def open(self):
        self.driver.get(FEED)
        self.wait_for_page_load()

    @allure.step('Дождаться загрузки страницы ленты заказов')
    def wait_for_page_load(self):
        self.wait_for_element(OrderFeedLocators.PAGE_TITLE, timeout=15)

    @allure.step('Получить счетчик "Выполнено за все время"')
    def get_total_counter(self):
        text = self.get_text(OrderFeedLocators.TOTAL_COUNTER)
        return int(text.replace(' ', ''))

    @allure.step('Получить счетчик "Выполнено за сегодня"')
    def get_today_counter(self):
        # Сначала ждем загрузки всей статистики
        self.wait_for_element(OrderFeedLocators.PAGE_TITLE, timeout=10)

        # Проверяем видимость счетчика
        if not self.is_visible(OrderFeedLocators.TODAY_COUNTER, timeout=3):
            print(f"Сегодняшний счетчик не виден, текущий URL: {self.driver.current_url}")
            print(f"Страница source: {self.driver.page_source[:1000]}")
            return 0

        text = self.get_text(OrderFeedLocators.TODAY_COUNTER)
        return int(text.replace(' ', ''))

    @allure.step('Проверить наличие заказа в работе')
    def is_order_in_progress(self, order_number):
        elements = self.driver.find_elements(*OrderFeedLocators.ORDERS_IN_PROGRESS)
        for element in elements:
            if order_number in element.text:
                return True
        return False

    @allure.step('Нажать "Лента заказов" в шапке')
    def click_order_feed_button(self):
        self.click(HeaderLocators.ORDER_FEED_BUTTON)

    @allure.step('Нажать "Конструктор" в шапке')
    def click_constructor_button(self):
        self.click(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Дождаться загрузки страницы ленты заказов')
    def wait_for_page_load(self):
        # Ждем исчезновения оверлея с главной страницы
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)
        self.wait_for_element(OrderFeedLocators.PAGE_TITLE, timeout=30)