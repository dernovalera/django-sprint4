# Блогикум

Учебный блог на Django. На сайте можно читать публикации, а после регистрации можно создавать свои посты и оставлять комментарии.

## Локальный запуск

Понадобится Python 3.12. Из корня проекта выполни команды для macOS или Linux:

```bash
python3.12 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cd blogicum
python manage.py migrate
python manage.py loaddata ../db.json
python3 manage.py runserver
```

Команда `loaddata` заполняет базу учебными публикациями и категориями. Выполни ее при первом запуске с новой базой.

Открой [главную страницу](http://127.0.0.1:8000/). Чтобы написать пост или оставить комментарий, зарегистрируйся на сайте.
