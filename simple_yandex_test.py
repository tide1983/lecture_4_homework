from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def simple_yandex_test():
    """Простой тест для проверки работы с Яндекс"""
    print("🚀 Запускаем простой тест Яндекс...")
    
    driver = webdriver.Chrome()
    
    try:
        # 1. Открываем страницу
        driver.get("https://passport.yandex.ru/auth/")
        print("✅ Страница открыта")
        
        # 2. Ждем загрузки
        time.sleep(5)
        
        # 3. Ищем ЛЮБОЕ поле для ввода
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"📝 Найдено полей ввода: {len(inputs)}")
        
        for i, inp in enumerate(inputs):
            print(f"  {i+1}. type: {inp.get_attribute('type')}, name: {inp.get_attribute('name')}")
        
        # 4. Пробуем найти поле для логина (текстовое)
        text_inputs = [inp for inp in inputs if inp.get_attribute('type') in ['text', 'email', '']]
        if text_inputs:
            login_field = text_inputs[0]
            login_field.send_keys("test@example.com")
            print("✅ Текст введен в поле логина")
        else:
            print("❌ Текстовые поля не найдены")
        
        # 5. Ищем кнопку
        buttons = driver.find_elements(By.TAG_NAME, "button")
        submit_buttons = [btn for btn in buttons if btn.get_attribute('type') == 'submit' or 'войти' in btn.text.lower()]
        
        if submit_buttons:
            print(f"✅ Найдены кнопки: {[btn.text for btn in submit_buttons]}")
        else:
            print("❌ Кнопки не найдены")
        
        # 6. Скриншот
        driver.save_screenshot("simple_test_result.png")
        print("📸 Скриншот сохранен: simple_test_result.png")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False
    finally:
        driver.quit()

if __name__ == "__main__":
    success = simple_yandex_test()
    if success:
        print("🎉 Простой тест завершен успешно!")
    else:
        print("💥 Простой тест не удался")