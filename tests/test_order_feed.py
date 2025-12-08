import allure
from selenium.webdriver.support.wait import WebDriverWait
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.feature('Лента заказов')
class TestOrderFeed:

    @allure.title('Увеличение счетчика "Выполнено за все время" при создании заказа')
    def test_total_counter_increases(self, authenticated_user):
        driver = authenticated_user
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        order_feed_page.click_order_feed_button()
        total_before = order_feed_page.get_total_counter()

        order_feed_page.click_constructor_button()
        order_number = main_page.make_order()

        order_feed_page.click_order_feed_button()

        # Ждем увеличения счетчика
        WebDriverWait(driver, 10).until(
            lambda d: order_feed_page.get_total_counter() > total_before
        )

        total_after = order_feed_page.get_total_counter()
        assert total_after > total_before

    @allure.title('Увеличение счетчика "Выполнено за сегодня" при создании заказа')
    def test_today_counter_increases(self, authenticated_user):
        driver = authenticated_user
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        order_feed_page.click_order_feed_button()
        today_before = order_feed_page.get_today_counter()

        order_feed_page.click_constructor_button()
        order_number = main_page.make_order()

        order_feed_page.click_order_feed_button()
        today_after = order_feed_page.get_today_counter()

        assert today_after > today_before

    @allure.title('Появление номера заказа в разделе "В работе"')
    def test_order_appears_in_progress(self, authenticated_user):
        driver = authenticated_user
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        order_number = main_page.make_order()

        order_feed_page.click_order_feed_button()

        WebDriverWait(driver, 30).until(
            lambda d: order_feed_page.is_order_in_progress(order_number)
        )

        assert order_feed_page.is_order_in_progress(order_number)