from selenium.webdriver.common.by import By

class MainPageLocators:
    # Локатор для кнопки куки
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    # Локаторы кнопок заказать
    TOP_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']")
    BOTTOM_ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']")

    # Локатор для кнопки вопроса 
    @staticmethod
    def get_question_locator(index):
        return (By.XPATH, f"//div[@id = 'accordion__heading-{index}']")
    
    # Локатор для элемента с текстом ответа
    @staticmethod
    def get_answer_locator(index):
        return (By.XPATH, f"//div[@id='accordion__panel-{index}']")