# Развертывание на PythonAnywhere

Этот проект можно разместить бесплатно на PythonAnywhere. Оно даёт реальную ссылку вида `https://<username>.pythonanywhere.com`.

## Что уже сделал
- добавил `requirements.txt`
- добавил `STATIC_ROOT = BASE_DIR / 'staticfiles'`
- изменил `settings.py` для использования среды (`DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_SECRET_KEY`)
- добавил `.gitignore`

## Как задеплоить

### Вариант 1: Render.com (рекомендуется)

1. Зарегистрируйся на Render: https://render.com
2. Создай новый Web Service
   - `Environment` → `Python`
   - `Build Command` → `pip install -r requirements.txt`
   - `Start Command` → `gunicorn my_site.wsgi --chdir my_site`
3. Загрузите код на GitHub и подключите репозиторий к Render либо загрузите репозиторий вручную
4. Убедись, что `requirements.txt`, `Procfile` и `render.yaml` находятся в корне проекта
5. В разделе `Environment` добавь переменные:
   - `DJANGO_DEBUG=False`
   - `DJANGO_ALLOWED_HOSTS=<your-app>.onrender.com`
   - `DJANGO_CSRF_TRUSTED_ORIGINS=https://<your-app>.onrender.com`
   - `DJANGO_SECRET_KEY=<длинная-секретная-строка>`
   - `DATABASE_URL=<postgres://...>` (опционально, если ты используешь PostgreSQL вместо sqlite)
5. После сборки запусти `python manage.py collectstatic` на сервере, если Render не сделал это автоматически

> Проект теперь поддерживает `DATABASE_URL`, поэтому можно подключить внешнюю базу данных. По умолчанию он будет использовать `sqlite:///{DB_PATH}` для локальной разработки.

### Вариант 2: PythonAnywhere

1. Зарегистрируйся на PythonAnywhere: https://www.pythonanywhere.com
2. Создай новый Web App
   - выбор: `Manual configuration`
   - Python 3.14
   - WSGI configuration: `my_site.wsgi`
3. Скопируй проект на PythonAnywhere
   - можно загрузить через `Files` или `git clone` из репозитория
4. Установи зависимости в виртуальном окружении
   - `pip install -r requirements.txt`
5. Собери статику
   - `python manage.py collectstatic`
6. Укажи `ALLOWED_HOSTS` в `Web` → `Environment variables`
   - `DJANGO_ALLOWED_HOSTS=<yourusername>.pythonanywhere.com`
   - `DJANGO_DEBUG=False`

## Дополнительно
- Если хочешь, могу помочь и с загрузкой проекта на GitHub, чтобы потом использовать Render.com или Railway.
