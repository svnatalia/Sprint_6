import allure
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

    # Находим кнопку куки и кликаем по ней
    @allure.step("Принять куки (если есть баннер)")
    def accept_cookies(self):
        try:
            element = self.find_element_with_wait(MainPageLocators.COOKIE_BUTTON)
            element.click()
        except Exception:
            pass
    
    def scroll_to_faq(self):
        # Убираем плашку куки
        self.accept_cookies()
        # Скролл до FAQ
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    @allure.step("Кликнуть на вопрос FAQ с индексом: {index}")
    def click_faq_question(self, index):

        # Получаем готовый локатор для нужного вопроса
        question_locator = MainPageLocators.get_question_locator(index)
        element = self.find_element_with_wait(question_locator)
        
        # Центрируем конкретный вопрос на экране
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        
        # Кликаем через JavaScript, чтобы картинки (например, scooter.png) не перехватывали клик
        self.driver.execute_script("arguments[0].click();", element) 

    @allure.step("Получить текст ответа FAQ с индексом: {index}")    
    def get_faq_answer_text(self, index):
        # Получаем готовый локатор для нужного ответа
        answer_locator = MainPageLocators.get_answer_locator(index)
        element = self.find_element_with_wait(answer_locator)
        return element.text
    
    # Клик по верхней кнопке «Заказать»
    @allure.step("Кликнуть по верхней кнопке 'Заказать'")
    def click_top_order_button(self):
        self.find_element_with_wait(MainPageLocators.TOP_ORDER_BUTTON).click()

    # Клик по нижней кнопке «Заказать»
    @allure.step("Кликнуть по нижней кнопке 'Заказать'")
    def click_bottom_order_button(self):
        element = self.find_element_with_wait(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.click()
        