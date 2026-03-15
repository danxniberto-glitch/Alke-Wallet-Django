# Alke Wallet - Proyecto Módulo 7 Django

## Descripción del Proyecto

**Alke Wallet** es una billetera digital desarrollada con **Django** que permite gestionar clientes, cuentas bancarias y transacciones financieras. Implementa ORM, migraciones, consultas personalizadas, operaciones CRUD y aplicaciones preinstaladas de Django.

## Tecnologías Utilizadas 

* **Django 4.x** - Framework web
* **SQLite** - Base de datos desarrollo
* **HTML/CSS** - Frontend básico
* **Git/GitHub** - Control de versiones

## Estructura del Proyecto

```
alke\_wallet/
├── manage.py
├── alke\_wallet/          # Configuración Django
├── gestion/              # App principal
│   ├── models.py         # Cliente, Cuenta, Transaccion
│   ├── views.py          # CRUD Class-Based Views
│   ├── admin.py          # Panel admin
│   └── urls.py
├── templates/            # HTML templates
├── static/               # CSS/JS
└── README.md
```

## Modelos Implementados 

### Cliente (OneToOne con User)

```python
class Cliente(models.Model):
    usuario = models.OneToOneField(User, on\_delete=models.CASCADE)
    nombre = models.CharField(max\_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max\_length=20, blank=True)
```

### Cuenta (ForeignKey a Cliente)

```python
class Cuenta(models.Model):
    cliente = models.ForeignKey(Cliente, on\_delete=models.CASCADE)
    numero\_cuenta = models.CharField(max\_length=20, unique=True)
    saldo = models.DecimalField(max\_digits=12, decimal\_places=2)
```

### Transacción (Auto-relación)

```python
class Transaccion(models.Model):
    cuenta\_origen = models.ForeignKey(Cuenta, related\_name='transacciones\_salida')
    cuenta\_destino = models.ForeignKey(Cuenta, related\_name='transacciones\_entrada')
    tipo = models.CharField(choices=TIPO\_CHOICES)
    monto = models.DecimalField(max\_digits=12, decimal\_places=2)
```

## Funcionalidades Implementadas 

### 1\. **Migraciones**

```
python manage.py makemigrations
python manage.py migrate
```

### 2\. **Consultas Personalizadas (Shell)**

```python
# Filtros avanzados
Cliente.objects.filter(nombre\_\_istartswith='A')

# SQL raw
Cliente.objects.raw("SELECT \* FROM gestion\_cliente WHERE telefono IS NOT NULL")

# Conteo con cursor
cursor.execute("SELECT COUNT(\*) FROM gestion\_cliente")
```

### 3\. **CRUD Completo**

* **ListView** - Listar todos los registros
* **CreateView** - Formularios con CSRF
* **UpdateView** - Editar con pk dinámico
* **DeleteView** - Confirmación de borrado

### 4\. **Aplicaciones Preinstaladas**

* `django.contrib.admin` - Panel completo
* `django.contrib.auth` - Login/Logout
* `django.contrib.staticfiles` - CSS responsive

## Instalación y Ejecución 

### 1\. Clonar repositorio

```bash
git clone https://github.com/tu\_usuario/alke\_wallet.git
cd alke\_wallet
```

### 2\. Entorno virtual

```bash
python -m venv venv
# Windows:
venv\\Scripts\\activate
# Linux/Mac:
source venv/bin/activate
```

### 3\. Instalar dependencias

```bash
pip install django
```

### 4\. Migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5\. Superusuario

```bash
python manage.py createsuperuser
```

### 6\. Datos de prueba (opcional)

```bash
python manage.py shell < datos\_prueba.py
```

### 7\. Ejecutar servidor

```bash
python manage.py runserver
```

**Abrir:** http://127.0.0.1:8000/

## URLs Disponibles

|URL|Descripción|
|-|-|
|`/`|Página de inicio|
|`/clientes/`|Listado clientes|
|`/cuentas/`|Listado cuentas|
|`/transacciones/`|Listado transacciones|
|`/admin/`|Panel administrativo|
|`/accounts/login/`|Autenticación|

## Capturas de Pantalla 

### Shell - Consultas personalizadas

!\[Shell](screenshots/shell-consultas.png)

### Admin Django

!\[Admin](screenshots/admin-dashboard.png)

### CRUD Clientes

!\[Clientes](screenshots/clientes-crud.png)

### Responsive Design

!\[Mobile](screenshots/mobile-view.png)

## Pruebas Realizadas 

|Prueba|Estado|Descripción|
|-|-|-|
|Migraciones|✅|Modelos sincronizados|
|CRUD Clientes|✅|Create/Update/Delete|
|Consultas raw()|✅|SQL personalizado|
|Autenticación|✅|Login/Logout funcional|
|CSRF Protection|✅|Formularios seguros|

## Buenas Prácticas Implementadas

* \[x] **Relaciones ORM** (OneToOne, ForeignKey)
* \[x] **Migraciones versionadas**
* \[x] **Class-Based Views**
* \[x] **Templates DRY** (base.html)
* \[x] **CSRF tokens**
* \[x] **Responsive CSS**
* \[x] **Git workflow** (main + feature branches)

## Próximos Pasos 

* \[ ] API REST con Django REST Framework
* \[ ] Frontend React/Vue.js
* \[ ] PostgreSQL en producción
* \[ ] Tests unitarios
* \[ ] Docker deployment

## Autores

**Daniel Morales Hernandez** - Desarrollador Full Stack  
**Curso:** Módulo 7 - Django  
**Fecha:** Marzo 2026

\---

