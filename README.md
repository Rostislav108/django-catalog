# Интернет-магазин на Django (учебный проект)

Учебный проект курса: Django-приложение интернет-магазина. В проекте постепенно
добавляются новые возможности — сейчас подключена PostgreSQL, описаны модели
`Category`, `Product` и `Contact`, настроена админка, фикстуры и кастомная команда.

## Стек

| Инструмент | Версия |
|---|---|
| Python | 3.14 |
| Django | 6.1.4 |
| PostgreSQL | 18 |
| psycopg2-binary | 2.9.13 |
| python-dotenv | 1.2.4 |
| Pillow | 13.0.0 |
| IPython | 9.19.1 |
| Bootstrap | 5.3.3 (CDN) |

## Структура проекта

```
PythonProject3/
├── config/                          # настройки проекта (settings, urls, wsgi, asgi)
├── catalog/                         # приложение магазина
│   ├── migrations/                  # 0001_initial, 0002_contact
│   ├── management/commands/load_test_data.py   # кастомная команда загрузки
│   ├── models.py                    # Category, Product, Contact
│   ├── admin.py                     # настройка админки
│   ├── views.py                     # home, contacts
│   └── urls.py
├── templates/                       # home.html, contacts.html
├── fixtures/                        # categories.json, products.json
├── screenshots/                     # скриншоты работы в Django shell
├── static/
├── manage.py
├── pyproject.toml / poetry.lock
├── requirements.txt
├── .env.example                     # шаблон переменных окружения
└── .gitignore
```

## Подключение PostgreSQL

1. База данных создана вручную:

```sql
CREATE DATABASE catalog_db OWNER catalog_user;
CREATE ROLE catalog_user LOGIN PASSWORD 'catalog_pass';
```

2. Настройки подключения берутся из `.env` (шаблон — `.env.example`):

```
SECRET_KEY=...
DEBUG=True
DB_NAME=catalog_db
DB_USER=catalog_user
DB_PASSWORD=catalog_pass
DB_HOST=localhost
DB_PORT=5432
```

3. В `settings.py` используется `python-dotenv`, а `DATABASES` настроен на
`django.db.backends.postgresql` с `NAME`, `USER`, `PASSWORD`, `HOST`, `PORT`.

4. Файл `db.sqlite3` удалён из проекта; в `.gitignore` есть `.env`, `*.sqlite*`, `media/`.

## Модели

**Category** — `name` (наименование), `description` (описание);

**Product** — `name`, `description`, `image` (ImageField, `upload_to='products/'`),
`category` (ForeignKey → Category), `price`, `created_at` (auto_now_add),
`updated_at` (auto_now);

**Contact** — контактные данные магазина (`name`, `phone`, `email`, `address`).

У моделей заданы `Meta` (`verbose_name`, `verbose_name_plural`) и метод `__str__`.
Для работы `ImageField` установлен **Pillow**; медиафайлы отдаются в режиме DEBUG:
`MEDIA_URL = '/media/'`, `MEDIA_ROOT = BASE_DIR / 'media'`.

## Админка

- `Category`: в списке `id`, `name`;
- `Product`: в списке `id`, `name`, `price`, `category`, фильтр по категории,
  поиск по `name` и `description`;
- `Contact`: в списке `id`, `name`, `phone`, `email`.

Суперпользователь: `admin` (создан через `createsuperuser`).

## Django shell

Вход: `python manage.py shell` (интерфейс IPython).
Скриншоты сессии — в папке [`screenshots/`](screenshots):

| Файл | Что показано |
|---|---|
| `screenshots/shell_1.png` | создание категорий и продуктов через `objects.create()`, выборка категорий |
| `screenshots/shell_2.png` | все продукты, продукты категории, фильтры, обновление цены, удаление продукта |
| `screenshots/shell_3.png` | `dumpdata`, `loaddata` и кастомная команда `load_test_data` |

## Фикстуры и кастомная команда

```bash
python manage.py dumpdata catalog.category --indent 2 -o fixtures/categories.json
python manage.py dumpdata catalog.product --indent 2 -o fixtures/products.json
python manage.py loaddata fixtures/categories.json fixtures/products.json
```

Кастомная команда удаляет все продукты и категории, а затем загружает их из фикстур:

```bash
python manage.py load_test_data
# Удалено: продуктов — 4, категорий — 3
# Загружено: категорий — 3, продуктов — 4
```

## Дополнительные задания

- главная страница (`catalog.views.home`) выводит последние 5 созданных продуктов
  и печатает их в консоль;
- на странице контактов выводятся данные из модели `Contact`, заполненной через админку.

## Запуск

```bash
poetry install                 # или pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Страницы: `/` — главная, `/contacts/` — контакты, `/admin/` — админка.
