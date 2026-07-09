# Configuración de producción

## Django — settings.py para producción

```python
DEBUG = False
ALLOWED_HOSTS = ["tudominio.com"]

# Gestión de estáticos con hash en el nombre del fichero (cache busting automático)
STORAGES = {
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
}

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"   # destino de collectstatic
```

### Recopilar estáticos antes de desplegar

```bash
python manage.py collectstatic --noinput
```

Esto copia todos los estáticos de `uikit` (CSS, JS, vendor) a `staticfiles/`.
`ManifestStaticFilesStorage` añade un hash al nombre: `uikit.abc123.css`. Nginx sirve ese fichero con cache infinita; si el CSS cambia, el hash cambia y el navegador descarga la nueva versión.

---

## Nginx

Configuración completa para un proyecto Django con Gunicorn:

```nginx
server {
    listen 80;
    server_name tudominio.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name tudominio.com;

    ssl_certificate     /etc/letsencrypt/live/tudominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/tudominio.com/privkey.pem;

    # ── Compresión gzip ─────────────────────────────────────────────────────
    gzip              on;
    gzip_vary         on;
    gzip_proxied      any;
    gzip_comp_level   6;
    gzip_min_length   1024;
    gzip_types
        text/css
        application/javascript
        text/javascript
        application/json
        text/plain
        image/svg+xml;

    # ── Archivos estáticos ───────────────────────────────────────────────────
    # Cache larga para ficheros con hash (ManifestStaticFilesStorage)
    location /static/ {
        alias /ruta/al/proyecto/staticfiles/;
        expires 1y;
        add_header Cache-Control "public, immutable";
        access_log off;
    }

    # Cache corta para ficheros sin hash (media uploads, etc.)
    location /media/ {
        alias /ruta/al/proyecto/media/;
        expires 30d;
        add_header Cache-Control "public";
        access_log off;
    }

    # ── Aplicación Django ────────────────────────────────────────────────────
    location / {
        proxy_pass         http://127.0.0.1:8000;
        proxy_set_header   Host $host;
        proxy_set_header   X-Real-IP $remote_addr;
        proxy_set_header   X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header   X-Forwarded-Proto $scheme;

        # Necesario para HTMX y Alpine (evita errores de CSRF con proxies)
        proxy_set_header   X-Forwarded-Host $host;
    }
}
```

### Pesos reales servidos con gzip activado

| Fichero | Sin gzip | Con gzip |
|---|---|---|
| `uikit.css` | 42 KB | ~13 KB |
| `uikit.js` | 22 KB | ~5 KB |
| `alpine.min.js` | 46 KB | ~14 KB |
| `htmx.min.js` | 51 KB | ~16 KB |
| **Total** | **161 KB** | **~48 KB** |

---

## Gunicorn

Configuración recomendada (`gunicorn.conf.py`):

```python
bind = "127.0.0.1:8000"
workers = 3          # regla: 2 × núcleos_CPU + 1
worker_class = "sync"
timeout = 30
accesslog = "/var/log/gunicorn/access.log"
errorlog  = "/var/log/gunicorn/error.log"
```

Arrancar con systemd o supervisor:

```bash
gunicorn config.wsgi:application -c gunicorn.conf.py
```

---

## CSRF con proxies

Si Django devuelve errores 403 en formularios HTMX detrás de nginx, añadir a `settings.py`:

```python
CSRF_TRUSTED_ORIGINS = ["https://tudominio.com"]
```

---

## Seguridad adicional (recomendado)

```python
# settings.py
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT      = True
SESSION_COOKIE_SECURE    = True
CSRF_COOKIE_SECURE       = True
```
