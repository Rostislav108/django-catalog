"""Контроллеры приложения catalog."""

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from catalog.models import Contact, Product


def home(request: HttpRequest) -> HttpResponse:
    """Отображает главную страницу: последние 5 товаров.

    Args:
        request: HTTP-запрос.

    Returns:
        Ответ с отрендеренным шаблоном ``home.html``.
    """
    latest_products = Product.objects.select_related('category').order_by('-created_at')[:5]

    print('Последние 5 продуктов:')
    for product in latest_products:
        print(f'  {product.name} — {product.price} руб. ({product.category})')

    return render(request, 'home.html', {'products': latest_products})


def contacts(request: HttpRequest) -> HttpResponse:
    """Отображает страницу контактов и обрабатывает форму обратной связи.

    Args:
        request: HTTP-запрос (GET — показать страницу, POST — принять форму).

    Returns:
        Ответ с отрендеренным шаблоном ``contacts.html``.
    """
    if request.method == 'POST':
        name = (request.POST.get('name') or '').strip()
        phone = (request.POST.get('phone') or '').strip()
        text = (request.POST.get('message') or '').strip()

        if name and phone and text:
            messages.success(
                request,
                f'Спасибо, {name}! Сообщение отправлено, мы свяжемся с вами по номеру {phone}.',
            )
            return redirect('catalog:contacts')
        messages.error(request, 'Заполните, пожалуйста, все поля формы.')

    return render(request, 'contacts.html', {'contacts': Contact.objects.all()})
