# gestion/urls.py
from django.urls import path
from .views import (
    ClienteListView,
    ClienteCreateView,
    ClienteUpdateView,
    ClienteDeleteView,
    CuentaListView,
    CuentaCreateView,
    CuentaUpdateView,
    CuentaDeleteView,
    TransaccionListView,
    TransaccionCreateView,
)

urlpatterns = [
    path("clientes/", ClienteListView.as_view(), name="cliente_list"),
    path("clientes/nuevo/", ClienteCreateView.as_view(), name="cliente_create"),
    path("clientes/<int:pk>/editar/", ClienteUpdateView.as_view(), name="cliente_update"),
    path("clientes/<int:pk>/eliminar/", ClienteDeleteView.as_view(), name="cliente_delete"),

    path("cuentas/", CuentaListView.as_view(), name="cuenta_list"),
    path("cuentas/nueva/", CuentaCreateView.as_view(), name="cuenta_create"),
    path("cuentas/<int:pk>/editar/", CuentaUpdateView.as_view(), name="cuenta_update"),
    path("cuentas/<int:pk>/eliminar/", CuentaDeleteView.as_view(), name="cuenta_delete"),

    path("transacciones/", TransaccionListView.as_view(), name="transaccion_list"),
    path(
        "transacciones/nueva/",
        TransaccionCreateView.as_view(),
        name="transaccion_create",
    ),
]
