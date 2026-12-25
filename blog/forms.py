"""Формы приложения blog."""

from django import forms

from blog.models import BlogPost


class BlogPostForm(forms.ModelForm):
    """Форма создания и редактирования блоговой записи."""

    class Meta:
        model = BlogPost
        fields = ['title', 'content', 'preview', 'is_published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Заголовок статьи'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'placeholder': 'Текст статьи'}),
            'preview': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
