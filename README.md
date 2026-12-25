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

## Страницы каталога (шаблоны и формы)

| Адрес | View | Что показывает |
|---|---|---|
| `/` | `catalog.views.ProductListView` | список товаров в цикле `{% for %}`: изображение, название, цена, описание, обрезанное до 100 знаков (`truncatechars:100`); постраничный вывод (по 6 товаров) |
| `/products/<int:pk>/` (name `product_detail`) | `catalog.views.ProductDetailView` | страница товара: название, категория, цена, описание, изображение, даты; ссылка «Назад в каталог» |
| `/products/add/` (name `product_add`) | `catalog.views.ProductCreateView` | форма добавления товара (`ProductForm`, `ModelForm`): обязательные поля, проверка цены > 0, `csrf_token`, ошибки выводятся под полями, товар сохраняется в БД |
| `/contacts/` | `catalog.views.ContactsView` | контакты из модели `Contact` + форма обратной связи |

Данные на главной берутся запросом `Product.objects.all()`.

Шаблоны:

- `templates/base.html` — общий шаблон: шапка, блок сообщений, `{% block content %}`, подвал, стили;
- `templates/includes/menu.html` — подшаблон главного меню, подключается в `base.html` через `{% include %}`;
- `templates/home.html`, `product_detail.html`, `product_form.html`, `contacts.html` — наследуют `base.html` (`{% extends 'base.html' %}`).

## Блог (приложение `blog`)

Модель `BlogPost` (`blog/models.py`): `title` (заголовок), `content` (содержание),
`preview` (превью-изображение), `created_at` (дата создания), `is_published`
(признак публикации), `views_count` (количество просмотров). `Meta` с `verbose_name`
и `verbose_name_plural`, метод `__str__`.

CRUD на CBV (все шаблоны наследуют `base.html`, меню — из `includes/menu.html`):

| Адрес | Класс | Что делает |
|---|---|---|
| `/blogs/` (name `post_list`) | `BlogPostListView` | список статей: `get_queryset` → `filter(is_published=True)` — только опубликованные |
| `/blogs/<int:pk>/` (name `post_detail`) | `BlogPostDetailView` | страница статьи; `get_object` увеличивает `views_count` на 1, при 100 просмотрах отправляет письмо-поздравление (`send_mail`, консольный backend) |
| `/blogs/create/` (name `post_create`) | `BlogPostCreateView` | создание статьи (форма `BlogPostForm`), после сохранения → страница статьи |
| `/blogs/<int:pk>/edit/` (name `post_update`) | `BlogPostUpdateView` | редактирование; `get_success_url` → страница отредактированной статьи |
| `/blogs/<int:pk>/delete/` (name `post_delete`) | `BlogPostDeleteView` | удаление с подтверждением, затем → `/blogs/` |

URL приложения подключены в `config/urls.py` через `path('blogs/', include('blog.urls'))`.

## Дополнительные задания

- на странице контактов выводятся данные из модели `Contact`, заполненной через админку;
- форма добавления товара (`/products/add/`) с проверкой полей и сохранением в БД;
- постраничный вывод списка товаров на главной (Paginator, по 6 на страницу);
- блог: письмо-поздравление при достижении статьёй 100 просмотров.

## Запуск

```bash
poetry install                 # или pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Страницы: `/` — главная, `/products/<pk>/` — товар, `/products/add/` — добавить товар,
`/contacts/` — контакты, `/blogs/` — блог, `/admin/` — админка.
