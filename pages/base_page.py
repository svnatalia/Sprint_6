import allure
import urls
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = urls.BASE_URL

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

    # Метод получения текущего URL
    def get_current_url(self):
        return self.driver.current_url

    # Метод ожидания открытия новой вкладки и переключение на неё
    @allure.step("Ожидать открытие новой вкладки и переключиться на неё")
    def switch_to_new_window(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])
    