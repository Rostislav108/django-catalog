"""Кастомная команда: очищает таблицы и загружает тестовые данные из фикстур."""

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand

from catalog.models import Category, Product


class Command(BaseCommand):
    """Удаляет все продукты и категории и загружает данные из фикстур."""

    help = 'Очищает базу и загружает тестовые категории и продукты из фикстур'

    def handle(self, *args, **options):
        deleted_products = Product.objects.all().delete()[0]
        deleted_categories = Category.objects.all().delete()[0]
        self.stdout.write(
            f'Удалено: продуктов — {deleted_products}, категорий — {deleted_categories}'
        )

        fixtures_dir = settings.BASE_DIR / 'fixtures'
        call_command(
            'loaddata',
            str(fixtures_dir / 'categories.json'),
            str(fixtures_dir / 'products.json'),
            verbosity=0,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Загружено: категорий — {Category.objects.count()}, '
                f'продуктов — {Product.objects.count()}'
            )
        )
