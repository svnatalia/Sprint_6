import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from selenium.webdriver.support.wait import WebDriverWait

@allure.epic("Функциональность заказа самоката")
@allure.feature("Оформление и переходы со страницы заказа")
class TestOrder:

    @pytest.mark.parametrize(
        "entry_point, user_data",
        [
            # Набор №1: 
            (
                "top", 
                {
                    "name": "Иван", "lastname": "Иванов", "address": "ул. Ленина, 12", 
                    "metro": "Черкизовская", "phone": "79991112233", "date": "12.07.2026", 
                    "days": "сутки", "color": "black", "comment": "Позвонить за час"
                }
            ),
            # Набор №2: 
            (
                "bottom", 
                {
                    "name": "Анна", "lastname": "Петрова", "address": "пр. Мира, 45", 
                    "metro": "Сокольники", "phone": "79995556677", "date": "15.07.2026", 
                    "days": "двое суток", "color": "grey", "comment": ""
                }
            )
        ]
    )

    @allure.title("Проверка создания заказа через точку входа: {entry_point}")
    @allure.description("Тест проверяет полный цикл оформления заказа от выбора кнопки до появления окна успешного подтверждения.")
    def test_scooter_order_flow(self, driver, entry_point, user_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.go_to_site()
        
        # Выбираем точку входа на главную страницу заказа
        if entry_point == "top":
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()
            
        # Проверяем, что успешно перешли на URL заказа
        assert driver.current_url == order_page.order_url, "Переход на страницу заказа не произошел!"
            
        # Заполняем первую форму ("Для кого самокат")
        order_page.fill_first_form(
            user_data["name"], user_data["lastname"], user_data["address"], 
            user_data["metro"], user_data["phone"]
        )
        
        # Заполняем вторую форму ("Про аренду")
        order_page.fill_second_form(
            user_data["date"], user_data["days"], user_data["color"], user_data["comment"]
        )
        
        # Кликаем «Да» в модальном окне подтверждения
        order_page.confirm_order()
        
        # Проверяем поп-ап создания заказа
        assert order_page.is_order_success_popup_displayed(), "Окно об успешном создании заказа не появилось!"

    # Проверяем, Логотипы
    @allure.title("Проверка клика по логотипу 'Самокат'")
    @allure.description("Тест проверяет, что клик на логотип 'Самокат' со страницы заказа возвращает пользователя на главную страницу.")
    def test_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.go_to_site()
        main_page.click_top_order_button()  
        
        # Кликаем по логотипу Самоката
        order_page.click_scooter_logo()
        
        # Проверяем, что URL снова стал главной страницей
        assert driver.current_url == main_page.base_url

    @allure.title("Проверка редиректа логотипа 'Яндекс' на ya.ru")
    @allure.description("Тест проверяет, что при клике на логотип 'Яндекс' в новой вкладке открывается главная страница Яндекса.")
    def test_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        main_page.go_to_site()
        main_page.click_top_order_button() 
        
        # Кликаем по логотипу Яндекса
        order_page.click_yandex_logo()
        
        # Ждем открытия новой вкладки 
        WebDriverWait(driver, 5).until(lambda d: len(d.window_handles) > 1)
        
        # Переключаемся на вкладку с индексом 1 (новая вкладка)
        driver.switch_to.window(driver.window_handles[1])
        
        # Ждем, пока в URL появится dzen.ru
        WebDriverWait(driver, 10).until(lambda d: "ya.ru" in d.current_url)
        assert "ya.ru" in driver.current_url