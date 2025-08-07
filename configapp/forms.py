from django import forms
from .models import drivers, orders

class DriverForm(forms.ModelForm):
    class Meta:
        model = drivers
        fields = '__all__'

class OrderForm(forms.ModelForm):
    class Meta:
        model = orders
        fields = '__all__'
