"""Формы приложения catalog."""

from django import forms

from catalog.models import Product


class ProductForm(forms.ModelForm):
    """Форма добавления нового товара."""

    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'category', 'price']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Наименование товара'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Описание'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        """Все поля, кроме изображения, обязательны."""
        super().__init__(*args, **kwargs)
        self.fields['description'].required = True
        self.fields['image'].required = False

    def clean_price(self):
        """Цена должна быть больше нуля."""
        price = self.cleaned_data.get('price')
        if price is not None and price <= 0:
            raise forms.ValidationError('Цена должна быть больше нуля')
        return price
