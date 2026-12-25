"""Контроллеры (CBV) приложения blog."""

from django.core.mail import send_mail
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from blog.forms import BlogPostForm
from blog.models import BlogPost


class BlogPostListView(ListView):
    """Список статей блога — только опубликованные."""

    model = BlogPost
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        """Возвращает только записи с положительным признаком публикации."""
        return BlogPost.objects.filter(is_published=True)


class BlogPostDetailView(DetailView):
    """Страница статьи: увеличивает счётчик просмотров."""

    model = BlogPost
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        """Увеличивает счётчик просмотров и при 100 просмотрах шлёт письмо."""
        post = super().get_object(queryset)
        post.views_count += 1
        post.save(update_fields=['views_count'])

        if post.views_count == 100:
            send_mail(
                'Статья набрала 100 просмотров',
                f'Поздравляем! Статья «{post.title}» достигла 100 просмотров.',
                'noreply@skystore.local',
                ['admin@example.com'],
                fail_silently=True,
            )

        return post


class BlogPostCreateView(CreateView):
    """Создание новой статьи."""

    model = BlogPost
    form_class = BlogPostForm
    template_name = 'blog/post_form.html'

    def get_success_url(self):
        """После создания открывает страницу новой статьи."""
        return reverse('blog:post_detail', kwargs={'pk': self.object.pk})


class BlogPostUpdateView(UpdateView):
    """Редактирование статьи."""

    model = BlogPost
    form_class = BlogPostForm
    template_name = 'blog/post_form.html'

    def get_success_url(self):
        """После сохранения открывает страницу отредактированной статьи."""
        return reverse('blog:post_detail', kwargs={'pk': self.object.pk})


class BlogPostDeleteView(DeleteView):
    """Удаление статьи."""

    model = BlogPost
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')
