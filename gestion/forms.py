# gestion/forms.py
from django import forms
from .models import Cliente, Cuenta, Transaccion

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "email", "telefono"]


class CuentaForm(forms.ModelForm):
    class Meta:
        model = Cuenta
        fields = ["cliente", "numero_cuenta", "saldo", "moneda", "activa"]


class TransaccionForm(forms.ModelForm):
    class Meta:
        model = Transaccion
        fields = [
            "cuenta_origen",
            "cuenta_destino",
            "tipo",
            "monto",
            "descripcion",
        ]
