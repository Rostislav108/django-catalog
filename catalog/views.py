"""Контроллеры приложения catalog."""

from django.contrib import messages
from django.core.paginator import Paginator
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from catalog.forms import ProductForm
from catalog.models import Contact, Product

PRODUCTS_PER_PAGE = 6


def home(request: HttpRequest) -> HttpResponse:
    """Главная страница: список всех товаров с постраничным выводом.

    Args:
        request: HTTP-запрос.

    Returns:
        Ответ с отрендеренным шаблоном ``home.html``.
    """
    products = Product.objects.all()
    paginator = Paginator(products, PRODUCTS_PER_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'home.html', {'page_obj': page_obj})


def product_detail(request: HttpRequest, pk: int) -> HttpResponse:
    """Страница с подробной информацией о товаре.

    Args:
        request: HTTP-запрос.
        pk: первичный ключ товара.

    Returns:
        Ответ с отрендеренным шаблоном ``product_detail.html``.
    """
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})


def product_add(request: HttpRequest) -> HttpResponse:
    """Добавление нового товара через форму.

    Args:
        request: HTTP-запрос (GET — показать форму, POST — принять и сохранить).

    Returns:
        Ответ с шаблоном формы или редирект на страницу созданного товара.
    """
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Товар «{product.name}» добавлен.')
            return redirect('catalog:product_detail', pk=product.pk)
    else:
        form = ProductForm()

    return render(request, 'product_form.html', {'form': form})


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
