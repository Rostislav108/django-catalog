"""Контроллеры (CBV) приложения catalog."""

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, TemplateView

from catalog.forms import ProductForm
from catalog.models import Contact, Product


class ProductListView(ListView):
    """Главная страница: список товаров с постраничным выводом."""

    model = Product
    template_name = 'home.html'
    paginate_by = 6


class ProductDetailView(DetailView):
    """Страница с подробной информацией о товаре."""

    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'product'


class ProductCreateView(CreateView):
    """Добавление нового товара через форму."""

    model = Product
    form_class = ProductForm
    template_name = 'product_form.html'

    def form_valid(self, form):
        """Сохраняет товар и добавляет сообщение об успехе."""
        response = super().form_valid(form)
        messages.success(self.request, f'Товар «{self.object.name}» добавлен.')
        return response

    def get_success_url(self):
        """После сохранения открывает страницу созданного товара."""
        return reverse_lazy('catalog:product_detail', kwargs={'pk': self.object.pk})


class ContactsView(TemplateView):
    """Страница контактов: контактные данные и форма обратной связи."""

    template_name = 'contacts.html'

    def get_context_data(self, **kwargs):
        """Добавляет в контекст контакты из базы данных."""
        context = super().get_context_data(**kwargs)
        context['contacts'] = Contact.objects.all()
        return context

    def post(self, request, *args, **kwargs):
        """Обрабатывает форму обратной связи."""
        name = (request.POST.get('name') or '').strip()
        phone = (request.POST.get('phone') or '').strip()
        text = (request.POST.get('message') or '').strip()

        if name and phone and text:
            messages.success(
                request,
                f'Спасибо, {name}! Сообщение отправлено, мы свяжемся с вами по номеру {phone}.',
            )
        else:
            messages.error(request, 'Заполните, пожалуйста, все поля формы.')

        return redirect('catalog:contacts')
