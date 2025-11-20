echo "@echo off
echo ========================================
echo ЗАПУСК ВСЕХ ТЕСТОВ ДОМАШНЕГО ЗАДАНИЯ
echo ========================================

echo.
echo 1. Задача 1: Unit-тесты Python...
pytest test_python_tasks.py -v

echo.
echo 2. Задача 2: API Яндекс.Диска...
pytest test_yandex_disk_api.py -v

echo.
echo 3. Задача 3: Selenium тесты...
pytest test_yandex_stable.py -v

echo.
echo 4. Финальный отчет...
python final_test_report.py

echo.
echo ========================================
echo ВСЕ ТЕСТЫ ЗАВЕРШЕНЫ!
echo ========================================
pause" > run_all_tests.bat