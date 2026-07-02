from selenium.webdriver.common.by import By

class OrderPageLocators:
   
    # Логотип «Самокат» в хедере
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    
    # Логотип «Яндекс» в хедере
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    # Имя 
    NAME_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Имя')]")
    
    # Фамилия
    LASTNAME_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Фамилия')]")
    
    # Адрес: куда привезти заказ
    ADDRESS_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Адрес: куда привезти заказ')]")
    
    # Поле выбора станции метро 
    METRO_STATION_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Станция метро')]")
    METRO_OPTION_TEMPLATE = "//div[@class='select-search__select']//button[div[text()='{station_name}']]"
    
    # Телефон: на него позвонит курьер
    PHONE_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Телефон: на него позвонит курьер')]")
    
    # Кнопка "Далее" для перехода ко второму шагу
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # Когда привезти самокат
    DATE_INPUT = (By.XPATH, "//input[contains(@placeholder, '* Когда привезти самокат')]")
    
    # Срок аренды» 
    #RENT_TIME_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-control') and text(), '* Срок аренды']")
    RENT_TIME_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-root')]")
    RENT_TIME_OPTION_TEMPLATE = "//div[contains(@class, 'Dropdown-option') and text()='{days}']"
    
    # Чекбокс 
    COLOR_BLACK_CHECKBOX = (By.ID, "black")
    COLOR_GREY_CHECKBOX = (By.ID, "grey")
    
    # Комментарий для курьера
    COMMENT_INPUT = (By.XPATH, "//input[contains(@placeholder, 'Комментарий для курьера')]")
    
    # Финальная кнопка «Заказать» 
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']")

    # Кнопка «Да» в модальном окне подтверждения заказа
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[text()='Да']")

    # Сообщение о подтверждении заказа
    ORDER_SUCCESS_HEADER = (By.XPATH, "//*[contains(text(), 'Заказ оформлен')]")