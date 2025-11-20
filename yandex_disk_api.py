import requests
import time

class YandexDiskAPI:
    def __init__(self, token):
        self.token = token
        self.base_url = "https://cloud-api.yandex.net/v1/disk/resources"
        self.headers = {
            "Authorization": f"OAuth {token}",
            "Content-Type": "application/json"
        }
    
    def create_folder(self, folder_path):
        """Создание папки на Яндекс.Диске"""
        url = self.base_url
        params = {"path": folder_path}
        
        response = requests.put(url, headers=self.headers, params=params)
        return response
    
    def check_folder_exists(self, folder_path):
        """Проверка существования папки"""
        url = self.base_url
        params = {"path": folder_path}
        
        response = requests.get(url, headers=self.headers, params=params)
        return response.status_code == 200
    
    def get_files_list(self):
        """Получение списка файлов"""
        url = f"{self.base_url}/files"
        response = requests.get(url, headers=self.headers)
        return response