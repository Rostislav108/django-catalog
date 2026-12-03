# Интернет-магазин на Django (учебный проект)

Учебный проект курса: Django-приложение интернет-магазина, которое дорабатывается
на каждом уроке. Сейчас реализованы главная страница и страница контактов
с формой обратной связи.

## Стек

| Инструмент | Версия |
|---|---|
| Python | 3.14 |
| Django | 6.1.4 |
| Poetry | 2.4.1 |
| Bootstrap | 5.3.3 (CDN) |
| БД | SQLite |

## Структура проекта

```
PythonProject3/
├── config/                  # настройки проекта
│   ├── settings.py
│   ├── urls.py              # include('catalog.urls')
│   ├── wsgi.py
│   └── asgi.py
├── catalog/                 # приложение магазина
│   ├── urls.py              # маршруты приложения (app_name = "catalog")
│   ├── views.py             # контроллеры home и contacts
│   ├── models.py
│   ├── admin.py
│   └── apps.py
├── templates/
│   ├── home.html            # главная страница
│   └── contacts.html        # контакты + форма обратной связи
├── static/css/style.css     # доп. стили поверх Bootstrap
├── manage.py
├── db.sqlite3
├── pyproject.toml
├── requirements.txt
└── .gitignore
```

## Что реализовано

- **Приложение `catalog`** создано и зарегистрировано в `INSTALLED_APPS`;
- **маршруты** — `catalog/urls.py` с `app_name = "catalog"`, подключены через
  `include("catalog.urls")` в `config/urls.py`;
- **главная страница** `/` → `catalog.views.home` → `templates/home.html`
  (за основу взят шаблон из урока Skystore: навбар, заголовок, три карточки товаров, футер);
- **контакты** `/contacts/` → `catalog.views.contacts` → `templates/contacts.html`
  (шаблон из урока: таблица с реквизитами + форма «Свяжитесь с нами»);
- **доп. задание:** форма обратной связи работает — поля `name`, `phone`, `message`
  принимаются в контроллере, после успешной отправки показывается сообщение
  «Спасибо, …! Сообщение отправлено…», пустая форма возвращает ошибку валидации.
  Использован паттерн POST → redirect → GET и `{% csrf_token %}`.

## Запуск

```bash
poetry install                      # или: pip install -r requirements.txt
poetry run python manage.py migrate
poetry run python manage.py runserver
```

Страницы:

- http://127.0.0.1:8000/ — главная
- http://127.0.0.1:8000/contacts/ — контакты
- http://127.0.0.1:8000/admin/ — админка

## Работа с Git

Проект ведётся по GitFlow:

- `main` — стабильная версия;
- `develop` — ветка разработки, сюда вливаются домашки через pull request;
- `homework` — ветка домашней работы.

```bash
git checkout homework
git add .
git commit -m "feat: главная страница, контакты и форма обратной связи"
git push -u origin homework
```

Далее на GitHub: **Compare & pull request** → база `develop` ← сравнение `homework` →
**Create pull request**. Ссылка на PR и есть ссылка для сдачи домашки.
