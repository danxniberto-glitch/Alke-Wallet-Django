from django.shortcuts import render

# gestion/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Cliente, Cuenta, Transaccion

# Cliente
class ClienteListView(ListView):
    model = Cliente
    template_name = "gestion/cliente_list.html"
    context_object_name = "clientes"


class ClienteCreateView(CreateView):
    model = Cliente
    fields = ["nombre", "email", "telefono"]
    template_name = "gestion/cliente_form.html"
    success_url = reverse_lazy("cliente_list")


class ClienteUpdateView(UpdateView):
    model = Cliente
    fields = ["nombre", "email", "telefono"]
    template_name = "gestion/cliente_form.html"
    success_url = reverse_lazy("cliente_list")


class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = "gestion/cliente_confirm_delete.html"
    success_url = reverse_lazy("cliente_list")


# Cuenta
class CuentaListView(ListView):
    model = Cuenta
    template_name = "gestion/cuenta_list.html"
    context_object_name = "cuentas"


class CuentaCreateView(CreateView):
    model = Cuenta
    fields = ["cliente", "numero_cuenta", "saldo", "moneda", "activa"]
    template_name = "gestion/cuenta_form.html"
    success_url = reverse_lazy("cuenta_list")


class CuentaUpdateView(UpdateView):
    model = Cuenta
    fields = ["cliente", "numero_cuenta", "saldo", "moneda", "activa"]
    template_name = "gestion/cuenta_form.html"
    success_url = reverse_lazy("cuenta_list")


class CuentaDeleteView(DeleteView):
    model = Cuenta
    template_name = "gestion/cuenta_confirm_delete.html"
    success_url = reverse_lazy("cuenta_list")


# Transaccion
class TransaccionListView(ListView):
    model = Transaccion
    template_name = "gestion/transaccion_list.html"
    context_object_name = "transacciones"


class TransaccionCreateView(CreateView):
    model = Transaccion
    fields = [
        "cuenta_origen",
        "cuenta_destino",
        "tipo",
        "monto",
        "descripcion",
    ]
    template_name = "gestion/transaccion_form.html"
    success_url = reverse_lazy("transaccion_list")
