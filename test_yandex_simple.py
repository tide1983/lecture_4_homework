import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestYandexSimple:
    """Простые и надежные тесты для Яндекс"""
    
    @pytest.fixture
    def driver(self):
        driver = webdriver.Chrome()
        driver.implicitly_wait(10)
        yield driver
        driver.quit()
    
    def test_page_loads(self, driver):
        """Тест: страница загружается"""
        driver.get("https://passport.yandex.ru/auth/")
        assert "Авторизация" in driver.title
        assert "passport.yandex.ru" in driver.current_url
    
    def test_phone_input_exists(self, driver):
        """Тест: поле для телефона существует и работает"""
        driver.get("https://passport.yandex.ru/auth/")
        
        # Ждем и находим поле для телефона
        phone_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "passp-field-phone"))
        )
        
        # Проверяем что поле видимо
        assert phone_field.is_displayed()
        
        # Проверяем ввод текста
        phone_field.send_keys("123")
        assert phone_field.get_attribute('value') == "123"
    
    def test_submit_button_exists(self, driver):
        """Тест: кнопка отправки существует"""
        driver.get("https://passport.yandex.ru/auth/")
        
        # Находим кнопку
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
        )
        
        # Проверяем кнопку
        assert submit_button.is_displayed()
        assert submit_button.is_enabled()
        assert "Войти" in submit_button.text