from django.contrib import admin

# gestion/admin.py
from django.contrib import admin
from .models import Cliente, Cuenta, Transaccion

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "telefono", "fecha_registro")
    search_fields = ("nombre", "email")


@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = ("numero_cuenta", "cliente", "saldo", "moneda", "activa")
    list_filter = ("activa", "moneda")


@admin.register(Transaccion)
class TransaccionAdmin(admin.ModelAdmin):
    list_display = ("tipo", "monto", "fecha", "cuenta_origen", "cuenta_destino")
    list_filter = ("tipo", "fecha")
