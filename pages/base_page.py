import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.education-services.ru/"

    # Метод для открытия сайта
    @allure.step("Открыть главную страницу сайта")
    def go_to_site(self):
        return self.driver.get(self.base_url)

    # Метод для поиска элемента с ожиданием

    def find_element_with_wait(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.visibility_of_element_located(locator),message=f"Не удалось найти элемент по локатору: {locator}")

    # Метод для клика по элементу
    @allure.step("Кликнуть по элементу с локатором: {locator}")
    def click_element(self, locator):
        element = self.find_element_with_wait(locator)
        element.click()
    