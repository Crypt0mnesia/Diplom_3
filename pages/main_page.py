import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.header_locators import HeaderLocators
from helpers.urls import MAIN


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open(self):
        self.driver.get(MAIN)
        self.main_page_loading_wait()

    @allure.step('Дождаться загрузки страницы')
    def main_page_loading_wait(self):
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)
        self.wait_for_element(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.step('Нажать кнопку "Войти в аккаунт"')
    def click_login_account_button(self):
        self.safe_click(MainPageLocators.LOGIN_ACCOUNT_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient(self):
        self.safe_click(MainPageLocators.INGREDIENT, MainPageLocators.OVERLAY)

    @allure.step('Проверить видимость модального окна')
    def is_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL)

    @allure.step('Проверить, что открылось окно деталей ингредиента')
    def is_ingredient_details_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL_TITLE)

    @allure.step('Получить название ингредиента в модальном окне')
    def get_modal_ingredient_name(self):
        return self.get_text(MainPageLocators.MODAL_INGREDIENT_NAME)

    @allure.step('Закрыть модальное окно')
    def close_modal(self):
        self.safe_click(MainPageLocators.MODAL_CLOSE, MainPageLocators.OVERLAY)
        self.wait_for_element_hide(MainPageLocators.MODAL)

    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_constructor(self):
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)
        self.wait_for_presence(MainPageLocators.CONSTRUCTOR_AREA)
        self.drag_and_drop_element(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_AREA)

    @allure.step('Получить значение счетчика')
    def get_counter_value(self):
        if not self.is_visible(MainPageLocators.COUNTER):
            return 0
        text = self.get_text(MainPageLocators.COUNTER)
        if text.isdigit():
            return int(text)
        return 0

    @allure.step('Оформить заказ')
    def make_order(self):
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)
        self.safe_click(MainPageLocators.ORDER_BUTTON, MainPageLocators.OVERLAY)
        self.wait_for_element(MainPageLocators.MODAL)
        self.wait_for_order_number_ready()
        order_number = self.get_order_number_from_modal()
        self.close_modal()
        return order_number

    @allure.step('Дождаться готовности номера заказа')
    def wait_for_order_number_ready(self):
        return self.wait_for_custom_condition(
            lambda d: len(self.get_text(MainPageLocators.MODAL_ORDER_NUMBER)) == 6,
        )

    @allure.step('Получить номер заказа из модального окна')
    def get_order_number_from_modal(self):
        return self.get_text(MainPageLocators.MODAL_ORDER_NUMBER)

    @allure.step('Добавить булку в конструктор для заказа')
    def add_bun_for_order(self):
        self.add_ingredient_to_constructor()
        self.wait_for_element(MainPageLocators.ORDER_BUTTON)

    @allure.step('Нажать "Лента заказов" в шапке')
    def click_order_feed_button(self):
        self.safe_click(HeaderLocators.ORDER_FEED_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Нажать "Конструктор" в шапке')
    def click_constructor_button(self):
        self.safe_click(HeaderLocators.CONSTRUCTOR_BUTTON, MainPageLocators.OVERLAY)
