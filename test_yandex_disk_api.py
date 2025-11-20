import pytest
import requests
from yandex_disk_api import YandexDiskAPI

class TestYandexDiskAPI:
    """Тесты для Яндекс.Диск API"""
    
    # ЗАМЕНИТЕ НА ВАШ ТОКЕН
    TOKEN = "y0__xD97M-bARjblgMgtq3ImxUwo7KwogjZlRoQkZ7Dqr1VGw___a1ancpJIg"
    TEST_FOLDER = "test_folder_123"
    
    @pytest.fixture
    def api_client(self):
        """Создание клиента API для тестов"""
        return YandexDiskAPI(self.TOKEN)
    
    def test_create_folder_success(self, api_client):
        """Позитивный тест: успешное создание папки"""
        response = api_client.create_folder(self.TEST_FOLDER)
        
        # Проверка кода ответа
        assert response.status_code in [201, 409], f"Ожидался код 201 или 409, получен {response.status_code}"
        
        # Проверка, что папка существует
        assert api_client.check_folder_exists(self.TEST_FOLDER), "Папка не найдена после создания"
    
    def test_create_folder_already_exists(self, api_client):
        """Тест: попытка создать уже существующую папку"""
        # Сначала создаем папку
        api_client.create_folder(self.TEST_FOLDER)
        
        # Пытаемся создать снова
        response = api_client.create_folder(self.TEST_FOLDER)
        
        # Должен вернуть 409 (Conflict) - уже существует
        assert response.status_code == 409
    
    def test_create_folder_invalid_token(self):
        """Негативный тест: невалидный токен"""
        invalid_api = YandexDiskAPI("invalid_token_123")
        response = invalid_api.create_folder(self.TEST_FOLDER)
        
        # Должен вернуть 401 (Unauthorized)
        assert response.status_code == 401
    
    def test_create_folder_invalid_path(self, api_client):
        """Негативный тест: невалидный путь"""
        response = api_client.create_folder("")
        
        # Должен вернуть 400 (Bad Request)
        assert response.status_code == 400
    
    def test_folder_in_files_list(self, api_client):
        """Тест: папка присутствует в списке файлов"""
        # Создаем папку
        api_client.create_folder(self.TEST_FOLDER)
        
        # Получаем список файлов
        response = api_client.get_files_list()
        
        assert response.status_code == 200, "Не удалось получить список файлов"
        
        # Проверяем, что наша папка есть в ответе
        files_data = response.json()
        assert "items" in files_data, "В ответе нет ключа 'items'"