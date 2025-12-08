from selenium.webdriver.common.by import By


class MainPageLocators:
    # Основные элементы конструктора
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[contains(text(), 'Соберите бургер')]")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")

    # Ингредиенты
    INGREDIENT = (By.XPATH, "//a[contains(@href, 'ingredient')][.//p[contains(text(), 'Флюоресцентная булка R2-D3')]]")
    COUNTER = (By.XPATH, "//div[contains(@class, 'counter_counter__ZNLkj')]")

    # Модальные окна
    MODAL = (By.CSS_SELECTOR, "[class*='Modal_modal']")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5XS')]")
    MODAL_TITLE = (By.XPATH, "//h2[contains(text(), 'Детали ингредиента')]")
    MODAL_INGREDIENT_NAME = (By.XPATH, "//p[contains(@class, 'text_type_main-medium')]")
    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div")

    # Область конструктора
    CONSTRUCTOR_AREA = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__l9dp_')]")

    # Заказ и подтверждение
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]//h2[contains(@class, 'Modal_modal__title')]")
    ORDER_MODAL = (By.XPATH, "//h2[contains(text(), 'Ваш заказ начали готовить')]/ancestor::div[contains(@class, 'Modal_modal__P3_V5')]")