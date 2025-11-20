# Домашнее задание: Тестирование на Python

## 📚 Описание
Домашнее задание к лекции 4 «Tests» курса по Python.

## 🎯 Задачи

### Задача 1: Unit-тесты
- Тестирование функций Python (площадь круга, палиндромы, Фибоначчи)
- 22 параметризованных теста
- Файлы: `python_tasks.py`, `test_python_tasks.py`

### Задача 2: API Яндекс.Диска  
- Тестирование REST API Яндекс.Диска
- Создание папок, проверка ошибок
- 5 тестов
- Файлы: `yandex_disk_api.py`, `test_yandex_disk_api.py`

### Задача 3: Selenium тесты
- Автоматизация тестирования авторизации Яндекс
- Адаптация под реальное поведение системы
- Файлы: `test_yandex_stable.py`, `test_yandex_corrected.py`

## 🚀 Запуск тестов

\`\`\`bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск всех тестов
./run_all_tests.bat

# Или по отдельности
pytest test_python_tasks.py -v
pytest test_yandex_disk_api.py -v  
pytest test_yandex_stable.py -v
\`\`\`

## 📊 Результаты
- Всего тестов: 30+
- Статус: ✅ Выполнено

## 📁 Структура проекта
\`\`\`
Tests/
├── python_tasks.py          # Функции для тестирования
├── test_python_tasks.py     # Unit-тесты
├── yandex_disk_api.py       # Клиент API Яндекс.Диска
├── test_yandex_disk_api.py  # Тесты API
├── test_yandex_stable.py    # Стабильные Selenium тесты
├── test_yandex_corrected.py # Тесты с форматированием
├── final_test_report.py     # Итоговый отчет
├── requirements.txt         # Зависимости
└── run_all_tests.bat       # Скрипт запуска
\`\`\`

