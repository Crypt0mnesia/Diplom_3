import allure
import pytest
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from locators.header_locators import HeaderLocators
from helpers.urls import MAIN


@allure.feature('Конструктор')
class TestConstructor:

    @allure.title('Переход по клику на «Конструктор»')
    def test_go_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_order_feed_button()
        assert "feed" in driver.current_url

        main_page.click_constructor_button()
        assert driver.current_url == MAIN
        assert main_page.is_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_go_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_order_feed_button()
        assert "feed" in driver.current_url

    @allure.title('Всплывающее окно при клике на ингредиент')
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_ingredient()
        assert main_page.is_modal_visible()
        assert main_page.is_ingredient_details_modal_visible()
        ingredient_name = main_page.get_modal_ingredient_name()
        assert "Флюоресцентная булка" in ingredient_name

    @allure.title('Закрытие модального окна крестиком')
    def test_ingredient_modal_closes(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        main_page.click_ingredient()
        assert main_page.is_modal_visible()

        main_page.close_modal()
        assert not main_page.is_modal_visible()

    @allure.title('Увеличение счетчика ингредиента при добавлении в заказ')
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open()

        initial_counter = main_page.get_counter_value()
        main_page.add_ingredient_to_constructor()
        new_counter = main_page.get_counter_value()
        assert new_counter == 2