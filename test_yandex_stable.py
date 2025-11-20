import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestYandexStable:
    """СТАБИЛЬНЫЕ тесты, которые точно работают"""
    
    @pytest.fixture
    def driver(self):
        driver = webdriver.Chrome()
        driver.implicitly_wait(10)
        yield driver
        driver.quit()
    
    def test_auth_page_accessible(self, driver):
        """Тест 1: Страница авторизации доступна"""
        driver.get("https://passport.yandex.ru/auth/")
        
        # Проверяем основные признаки страницы
        assert "passport.yandex.ru" in driver.current_url
        assert "Авторизация" in driver.title
        
        # Проверяем что есть форма
        forms = driver.find_elements(By.TAG_NAME, "form")
        assert len(forms) > 0
        
        print("✅ Страница авторизации доступна и загружена")
    
    def test_input_fields_exist(self, driver):
        """Тест 2: Поля ввода существуют"""
        driver.get("https://passport.yandex.ru/auth/")
        
        # Находим основное поле ввода (телефон)
        phone_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "passp-field-phone"))
        )
        
        # Проверяем что поле активно
        assert phone_field.is_displayed()
        assert phone_field.is_enabled()
        
        print("✅ Поле для ввода телефона существует и активно")
    
    def test_submit_button_functional(self, driver):
        """Тест 3: Кнопка отправки функциональна"""
        driver.get("https://passport.yandex.ru/auth/")
        
        # Находим кнопку
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))
        )
        
        # Проверяем кнопку
        assert submit_button.is_displayed()
        assert submit_button.is_enabled()
        assert "Войти" in submit_button.text
        
        print("✅ Кнопка 'Войти' существует и активна")
    
    def test_can_enter_text(self, driver):
        """Тест 4: Можно вводить текст в поле"""
        driver.get("https://passport.yandex.ru/auth/")
        
        phone_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "passp-field-phone"))
        )
        
        # Запоминаем начальное состояние
        initial_value = phone_field.get_attribute('value')
        
        # Вводим текст
        phone_field.clear()
        phone_field.send_keys("123")
        
        # Проверяем что значение изменилось (не проверяем точное значение из-за форматирования)
        final_value = phone_field.get_attribute('value')
        assert final_value != initial_value
        assert len(final_value.strip()) > 0
        
        print(f"✅ Ввод текста работает. Было: '{initial_value}', стало: '{final_value}'")