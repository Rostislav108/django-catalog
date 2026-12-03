"""Контроллеры приложения catalog."""

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render


def home(request: HttpRequest) -> HttpResponse:
    """Отображает главную страницу магазина.

    Args:
        request: HTTP-запрос.

    Returns:
        Ответ с отрендеренным шаблоном ``home.html``.
    """
    return render(request, "home.html")


def contacts(request: HttpRequest) -> HttpResponse:
    """Отображает страницу контактов и обрабатывает форму обратной связи.

    Args:
        request: HTTP-запрос (GET — показать страницу, POST — принять форму).

    Returns:
        Ответ с отрендеренным шаблоном ``contacts.html``.
    """
    if request.method == "POST":
        name = (request.POST.get("name") or "").strip()
        phone = (request.POST.get("phone") or "").strip()
        text = (request.POST.get("message") or "").strip()

        if name and phone and text:
            messages.success(
                request,
                f"Спасибо, {name}! Сообщение отправлено, мы свяжемся с вами по номеру {phone}.",
            )
            return redirect("catalog:contacts")
        messages.error(request, "Заполните, пожалуйста, все поля формы.")

    return render(request, "contacts.html")
