import allure
import urls
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Сохраняем URL страницы заказа, чтобы потом проверить его в тесте
        self.order_url = urls.ORDER_URL

    # Заполнение первой формы ("Для кого самокат") 
    @allure.step("Заполнить форму 'Для кого самокат' данными: имя={name}, фамилия={lastname}, адрес={address}, метро={metro_station}, телефон={phone}")
    def fill_first_form(self, name, lastname, address, metro_station, phone):
        self.find_element_with_wait(OrderPageLocators.NAME_INPUT).send_keys(name)
        self.find_element_with_wait(OrderPageLocators.LASTNAME_INPUT).send_keys(lastname)
        self.find_element_with_wait(OrderPageLocators.ADDRESS_INPUT).send_keys(address)
        
        # Выбор метро
        metro_input = self.find_element_with_wait(OrderPageLocators.METRO_STATION_INPUT)
        metro_input.click()
        metro_input.send_keys(metro_station)
        
        # Подставляем название станции
        station_xpath = OrderPageLocators.METRO_OPTION_TEMPLATE.format(station_name=metro_station)
        self.find_element_with_wait((By.XPATH, station_xpath)).click()
        
        self.find_element_with_wait(OrderPageLocators.PHONE_INPUT).send_keys(phone)
        self.find_element_with_wait(OrderPageLocators.NEXT_BUTTON).click()

    # Заполнение второй формы ("Про аренду")
    @allure.step("Заполнить форму 'Про аренду' данными: дата={date}, срок={rent_days}, цвет={color}, комментарий={comment}")
    def fill_second_form(self, date, rent_days, color, comment=""):
        # Календарь
        date_field = self.find_element_with_wait(OrderPageLocators.DATE_INPUT)
        date_field.click()
        date_field.send_keys(date)
        date_field.send_keys(Keys.ENTER)
        
        # Срок аренды
        self.find_element_with_wait(OrderPageLocators.RENT_TIME_DROPDOWN).click()
        rent_xpath = OrderPageLocators.RENT_TIME_OPTION_TEMPLATE.format(days=rent_days)
        self.find_element_with_wait((By.XPATH, rent_xpath)).click()
        
        # Выбор цвета
        if color == "black":
            self.find_element_with_wait(OrderPageLocators.COLOR_BLACK_CHECKBOX).click()
        elif color == "grey":
            self.find_element_with_wait(OrderPageLocators.COLOR_GREY_CHECKBOX).click()
            
        # Комментарий
        if comment:
            self.find_element_with_wait(OrderPageLocators.COMMENT_INPUT).send_keys(comment)
            
        # Клик на кнопку "Заказать"
        self.find_element_with_wait(OrderPageLocators.ORDER_BUTTON).click()

    # Клик "Да" в модальном окне 
    @allure.step("Подтвердить заказ (кликнуть 'Да' в модальном окне)")
    def confirm_order(self):
        self.find_element_with_wait(OrderPageLocators.CONFIRM_YES_BUTTON).click()

    # Проверка, что поп-ап заказа отобразился
    @allure.step("Проверить появление всплывающего окна об успешном заказе")
    def is_order_success_popup_displayed(self):
        element = self.find_element_with_wait(OrderPageLocators.ORDER_SUCCESS_HEADER)
        return element.is_displayed()

    # Действия с логотипами
    @allure.step("Кликнуть по логотипу 'Самокат'")
    def click_scooter_logo(self):
        self.find_element_with_wait(OrderPageLocators.SCOOTER_LOGO).click()

    @allure.step("Кликнуть по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        self.find_element_with_wait(OrderPageLocators.YANDEX_LOGO).click()

    # Метод появления нужного текста в URL новой страницы
    @allure.step("Проверить, что в URL новой вкладки содержится: {expected_part}")
    def check_url_contains(self, expected_part, timeout=10):
        from selenium.webdriver.support.wait import WebDriverWait
        return WebDriverWait(self.driver, timeout).until(lambda d: expected_part in d.current_url)