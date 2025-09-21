from django import forms

from ecommerce.models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'quantity']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Name", "autofocus": "true"}),
            'price': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Price"}),
            'quantity': forms.TextInput(attrs={'class': 'form-control', "placeholder": "Quantity"}),
        }

    def clean_name(self):
        name = (self.cleaned_data.get('name') or "").strip()
        if len(name) < 3:
            raise forms.ValidationError("Name must be at least 3 characters long")
        return name

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is None:
            raise forms.ValidationError("Price is required")
        if price <= 0:
            raise forms.ValidationError("Price must be positive")
        return price

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity is None:
            raise forms.ValidationError("Quantity is required")
        if quantity < 0:
            raise forms.ValidationError("Quantity cannot be negative")
        return quantity
