@echo off
cd /d "%~dp0"
echo Проверка Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python не найден! Установите Python с python.org и добавьте в PATH.
    pause
    exit /b 1
)
echo.
echo Создание виртуального окружения...
python -m venv .venv
call .venv\Scripts\activate.bat
echo.
echo Установка зависимостей...
pip install django gunicorn whitenoise
echo.
echo Применение миграций...
python manage.py migrate --noinput
echo.
echo Запуск сервера...
start http://127.0.0.1:8000
python manage.py runserver
pause
