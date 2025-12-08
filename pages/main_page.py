import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.header_locators import HeaderLocators
from helpers.urls import MAIN


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open(self):
        self.driver.get(MAIN)
        self.wait_for_page_load()

    @allure.step('Дождаться загрузки страницы')
    def wait_for_page_load(self):
        """Ждет полной загрузки страницы, включая исчезновение оверлея"""
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)
        self.wait_for_element(MainPageLocators.CONSTRUCTOR_TITLE, timeout=15)

    @allure.step('Нажать кнопку "Войти в аккаунт"')
    def click_login_account_button(self):
        self.safe_click(MainPageLocators.LOGIN_ACCOUNT_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Проверить наличие кнопки "Войти в аккаунт"')
    def is_login_account_button_visible(self):
        return self.is_visible(MainPageLocators.LOGIN_ACCOUNT_BUTTON, timeout=3)

    @allure.step('Проверить наличие кнопки "Оформить заказ"')
    def is_order_button_visible(self):
        return self.is_visible(MainPageLocators.ORDER_BUTTON, timeout=3)

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient(self):
        """Кликает на флюоресцентную булку с ожиданием оверлея"""
        self.safe_click(MainPageLocators.INGREDIENT, MainPageLocators.OVERLAY)

    @allure.step('Проверить видимость модального окна')
    def is_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL, timeout=3)

    @allure.step('Проверить, что открылось окно деталей ингредиента')
    def is_ingredient_details_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL_TITLE, timeout=3)

    @allure.step('Получить название ингредиента в модальном окне')
    def get_modal_ingredient_name(self):
        return self.get_text(MainPageLocators.MODAL_INGREDIENT_NAME)

    @allure.step('Закрыть модальное окно')
    def close_modal(self):
        # 1. Кликаем на крестик (safe_click сам ждет оверлей)
        self.safe_click(MainPageLocators.MODAL_CLOSE, MainPageLocators.OVERLAY)

        # 2. Ждем исчезновения модального окна
        self.wait_for_element_hide(MainPageLocators.MODAL, timeout=10)

        try:
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located(MainPageLocators.OVERLAY)
            )
        except:
            pass

    @allure.step('Добавить ингредиент в конструктор')
    def add_ingredient_to_constructor(self):
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)

        # Ждем наличие в DOM, а не видимость
        self.wait_for_presence(MainPageLocators.CONSTRUCTOR_AREA, timeout=15)

        self.drag_and_drop_element(MainPageLocators.INGREDIENT, MainPageLocators.CONSTRUCTOR_AREA)

    @allure.step('Получить значение счетчика')
    def get_counter_value(self):
        if not self.is_visible(MainPageLocators.COUNTER, timeout=1):
            return 0
        try:
            text = self.get_text(MainPageLocators.COUNTER)
            return int(text)
        except ValueError:
            return 0

    @allure.step('Оформить заказ')
    def make_order(self):
        self.wait_for_overlay_to_disappear(MainPageLocators.OVERLAY)

        # Клик на кнопку оформления заказа
        self.safe_click(MainPageLocators.ORDER_BUTTON, MainPageLocators.OVERLAY)

        # 1. Ждем появления модального окна
        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(MainPageLocators.MODAL)
        )

        # 2. Ждем пока номер заказа станет шестизначным (не 9999)
        WebDriverWait(self.driver, 30).until(
            lambda d: len(d.find_element(*MainPageLocators.MODAL)
                          .find_element(By.TAG_NAME, "h2")
                          .text.strip()) == 6
        )

        # 3. Получаем номер заказа
        modal = self.driver.find_element(*MainPageLocators.MODAL)
        order_number = modal.find_element(By.TAG_NAME, "h2").text.strip()
        print(f"Получен номер заказа: {order_number}")

        # 4. Ждем сообщение "Ваш заказ начали готовить" (опционально)
        try:
            WebDriverWait(self.driver, 5).until(
                lambda d: "Ваш заказ начали готовить" in d.page_source
            )
        except:
            pass

        # Закрываем модальное окно
        self.close_modal()

        return order_number


    @allure.step('Добавить булку в конструктор для заказа')
    def add_bun_for_order(self):
        """Добавляет булку в конструктор и ждет активации кнопки заказа"""
        self.add_ingredient_to_constructor()
        self.wait_for_element(MainPageLocators.ORDER_BUTTON, timeout=10)

    # --- Методы для работы с шапкой сайта ---

    @allure.step('Нажать "Лента заказов" в шапке')
    def click_order_feed_button(self):
        self.safe_click(HeaderLocators.ORDER_FEED_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Нажать "Конструктор" в шапке')
    def click_constructor_button(self):
        self.safe_click(HeaderLocators.CONSTRUCTOR_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Нажать "Личный кабинет" в шапке')
    def click_personal_account_button(self):
        self.safe_click(HeaderLocators.PERSONAL_ACCOUNT_BUTTON, MainPageLocators.OVERLAY)

    @allure.step('Нажать логотип')
    def click_logo(self):
        self.safe_click(HeaderLocators.LOGO, MainPageLocators.OVERLAY)