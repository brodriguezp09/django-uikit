# django-uikit

Shadcn-style UI components for Django. Precompiled Tailwind CSS — no Node.js required in your project.

## Philosophy

Components ship with their CSS already compiled. You install the package, link one stylesheet, and use the components. No Tailwind CLI, no npm, no build step on your side.

## Quick start (consumer)

```python
# settings.py
INSTALLED_APPS = [
    ...
    "uikit",
    "django_cotton",
]

STATICFILES_DIRS = []  # django-uikit registers its own static via AppConfig
```

```html
<!-- base.html -->
{% load static %}
<link rel="stylesheet" href="{% static 'uikit/css/uikit.css' %}">

<!-- uikit.js registers the Alpine components — it must load BEFORE Alpine -->
<script defer src="{% static 'uikit/js/uikit.js' %}"></script>
<script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script>
```

```html
<!-- any template -->
<c-button variant="primary">Click me</c-button>
```

## Dark mode

Add `class="dark"` to your `<html>` element. All components respond automatically.

## Requirements

- Python ≥ 3.10
- Django ≥ 4.2
- django-cotton ≥ 1.0

## Development

Building the CSS (requires Node 18+, only needed when modifying components):

```bash
cd tailwind
npm install
npm run build   # one-shot
npm run watch   # live reload
```

## License

MIT
