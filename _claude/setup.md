# Instalación y configuración de Django

## 1. Instalar la librería

```bash
# Desarrollo local (editable — los cambios en la librería se reflejan al instante)
pip install -e /ruta/a/django-uikit

# Desde GitHub
pip install git+https://github.com/brodriguezp09/django-uikit.git
```

Añadir al `requirements.txt` o `pyproject.toml` del proyecto:

```
django-uikit @ git+https://github.com/brodriguezp09/django-uikit.git
```

---

## 2. settings.py

```python
INSTALLED_APPS = [
    # ... apps de Django
    "uikit",         # ← la librería
    "django_cotton", # ← motor de componentes (dependencia)
]

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],  # carpeta de templates del proyecto
    "APP_DIRS": False,  # ← OBLIGATORIO: False para que funcione el loader de Cotton
    "OPTIONS": {
        "loaders": [
            "django_cotton.cotton_loader.Loader",          # ← primero Cotton
            "django.template.loaders.app_directories.Loader",
        ],
        "context_processors": [
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
        ],
    },
}]

# Archivos estáticos
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"   # para collectstatic en producción
```

---

## 3. Template base del proyecto

Cada proyecto necesita un `base.html` que cargue el CSS y JS de la librería.
Crea `templates/base.html`:

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{% block title %}Mi Proyecto{% endblock %}</title>
  {% load static %}
  <link rel="stylesheet" href="{% static 'uikit/css/uikit.css' %}">
  {% block extra_css %}{% endblock %}
</head>
<body>
  {% block body %}{% endblock %}

  <!-- uikit.js — componentes Alpine de la librería. DEBE ir antes que Alpine -->
  <script defer src="{% static 'uikit/js/uikit.js' %}"></script>
  <!-- Alpine.js — servido en local, sin CDN -->
  <script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script>
  <!-- HTMX — servido en local, sin CDN -->
  <script src="{% static 'uikit/js/vendor/htmx.min.js' %}"></script>
  {% block extra_js %}{% endblock %}
</body>
</html>
```

**Orden de los scripts:** `uikit.js` registra los componentes interactivos en el evento
`alpine:init`, así que tiene que ejecutarse antes que `alpine.min.js`. Ambos llevan
`defer`, que garantiza ejecución en orden de aparición. Si Alpine carga primero, los
componentes complejos (dialog, dropdown, sheet…) quedan invisibles.

---

## 4. Django messages → toasts (opcional)

Si el proyecto usa `django.contrib.messages`, añade el componente de toasts justo antes del cierre de `</body>`:

```html
{% if messages %}
  <c-toasts :messages="messages" />
{% endif %}
```

---

## 5. URLs en desarrollo

Para servir estáticos en desarrollo añade a `urls.py`:

```python
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    # ... tus URLs
] + staticfiles_urlpatterns()
```

---

## 6. Verificar que todo funciona

En cualquier template extiende `base.html` y prueba un componente:

```html
{% extends "base.html" %}
{% block body %}
  <c-button>Hola mundo</c-button>
{% endblock %}
```

Si el botón aparece con estilos, la instalación es correcta.
