import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from seletools.actions import drag_and_drop

from helpers.data import TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ожидать видимости элемента')
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Ожидать исчезновения элемента')
    def wait_for_element_hide(self, locator, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step('Нажать на элемент')
    def click(self, locator, timeout=TIMEOUT):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step('Ввести текст')
    def input_text(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Получить текст элемента')
    def get_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step('Проверить видимость элемента')
    def is_visible(self, locator, timeout=1):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    @allure.step('Перетащить элемент')
    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)  # Ждем источник
        target = self.wait_for_element(target_locator)  # Ждем цель

        # Логирование для отладки
        print(f"Source: {source.location}, Target: {target.location}")

        # Используем seletools
        drag_and_drop(self.driver, source, target)

    @allure.step('Выполнить JavaScript скрипт')
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step('Дождаться полного исчезновения оверлея')
    def wait_for_overlay_to_disappear(self, overlay_locator, timeout=10):
        """
        Ждет, пока оверлей станет невидимым И перестанет блокировать события.
        """
        try:
            # Ждем невидимости элемента оверлея (не родителя)
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(overlay_locator)
            )
        except:
            # Если оверлея нет или он быстро исчез - просто продолжаем
            pass

    @allure.step('Кликнуть с ожиданием оверлея')
    def safe_click(self, locator, overlay_locator=None, timeout=10):
        """
        Безопасный клик, который ждет исчезновения оверлея.
        """
        if overlay_locator:
            self.wait_for_overlay_to_disappear(overlay_locator, timeout)

        # Стандартный клик после того, как оверлей ушел
        self.click(locator, timeout)

    @allure.step('Ожидать наличия элемента в DOM')
    def wait_for_presence(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )