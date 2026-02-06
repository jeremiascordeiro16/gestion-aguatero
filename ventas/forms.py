from django import forms
from .models import Entrega

class EntregaForm(forms.ModelForm):
    class Meta:
        model = Entrega
        fields = ['cantidad_llevada', 'cantidad_devuelta', 'precio_unidad', 'pago_realizado']
        
        # Aquí cambiamos los nombres técnicos por nombres amigables
        labels = {
            'cantidad_llevada': 'Bidones entregados (Llenos)',
            'cantidad_devuelta': 'Bidones recibidos (Vacíos)',
            'precio_unidad': 'Precio por unidad ($)',
            'pago_realizado': 'Dinero que pagó el cliente ($)',
        }
        
        widgets = {
            'cantidad_llevada': forms.NumberInput(attrs={'class': 'form-control form-control-lg'}),
            'cantidad_devuelta': forms.NumberInput(attrs={'class': 'form-control form-control-lg'}),
            'precio_unidad': forms.NumberInput(attrs={'class': 'form-control form-control-lg'}),
            'pago_realizado': forms.NumberInput(attrs={'class': 'form-control form-control-lg'}),
        }