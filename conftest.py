import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helpers.urls import MAIN
from helpers.data import Credentials
from pages.main_page import MainPage
from pages.login_page import LoginPage
from locators.main_page_locators import MainPageLocators


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    options = None
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(options=options)
    elif request.param == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(options=options)

    driver.set_window_size(1920, 1080)
    driver.get(MAIN)
    yield driver
    driver.quit()


@pytest.fixture
def authenticated_user(driver):
    main_page = MainPage(driver)
    login_page = LoginPage(driver)

    main_page.open()

    if main_page.is_login_account_button_visible():
        main_page.click_login_account_button()

    login_page.login(Credentials.EMAIL, Credentials.PASSWORD)

    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
    )

    main_page.add_bun_for_order()

    return driver