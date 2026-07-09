# django-uikit — Guía para Claude

Esta carpeta contiene todo lo que Claude necesita para integrar y usar `django-uikit` en cualquier proyecto Django.

## Cómo usar esta guía

Cuando el usuario te pida construir UI en un proyecto Django, lee estos ficheros en orden:

1. **`setup.md`** — Instalación y configuración de Django. Léelo primero siempre.
2. **`../CLAUDE.md`** — Referencia completa de todos los componentes y sus props.
3. **`patrones.md`** — Recetas para las interfaces más habituales (tablas, formularios, dashboards…).
4. **`tematizacion.md`** — Cómo adaptar colores, tipografía y dark mode a la marca del proyecto.
5. **`produccion.md`** — Configuración de nginx y Django para producción.

---

## ⚠️ Gotchas críticos — léelos antes de tocar nada

### 1. `APP_DIRS` debe ser `False`
Cotton necesita su propio loader. Si `APP_DIRS: True`, los componentes no se resuelven.
```python
"APP_DIRS": False,   # ← OBLIGATORIO
"OPTIONS": {
    "loaders": [
        "django_cotton.cotton_loader.Loader",   # ← primero
        "django.template.loaders.app_directories.Loader",
    ],
}
```

### 2. Nombres de fichero con guión bajo, nombres HTML con guión
Cotton convierte guiones a guiones bajos al resolver ficheros. En el HTML usa guiones,
el fichero en disco lleva guiones bajos:

| HTML | Fichero en disco |
|------|-----------------|
| `<c-card-header>` | `cotton/card_header.html` |
| `<c-icon.arrow-up>` | `cotton/icon/arrow_up.html` |

Si creas un componente nuevo y da `TemplateDoesNotExist`, revisa que el fichero
use guiones bajos, no guiones.

### 3. `{{ attrs }}` en componentes propios
Si creas componentes Cotton propios, usa doble llave `{{ attrs }}` para propagar
atributos HTML al elemento raíz. Triple llave `{{{ attrs }}}` es sintaxis inválida
en Django y lanzará `TemplateSyntaxError`.

### 4. `uikit.js` debe cargarse ANTES que Alpine
Los componentes interactivos (dialog, sheet, dropdown, menubar, nav-menu, sidebar,
datepicker, toasts, rich-textarea, table-expand-row) están registrados como
`Alpine.data()` en `uikit/js/uikit.js`. Si ese fichero falta o se carga después
de Alpine, los componentes quedan **invisibles** (el `x-cloak` nunca se quita)
y la consola muestra `uikitDialog is not defined` o similar.

```html
<script defer src="{% static 'uikit/js/uikit.js' %}"></script>          <!-- 1º -->
<script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script> <!-- 2º -->
```

Ambos con `defer` se ejecutan en orden de aparición.

### 5. Nunca CDN en producción
uikit.js, Alpine.js y HTMX se sirven desde estáticos locales:
```html
<script defer src="{% static 'uikit/js/uikit.js' %}"></script>
<script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script>
<script src="{% static 'uikit/js/vendor/htmx.min.js' %}"></script>
```

### 6. No usar internals de Alpine para controlar componentes
Para cerrar modales/sheets usa `data-dialog-close` / `data-sheet-close`, o el
evento custom `uikit-dialog-close` / `uikit-sheet-close` (con `bubbles: true`).
Nunca `__x`, `_x_dataStack` ni `$data.open` — no son API pública.

## Principios de uso

- Usa siempre componentes `<c-*>` de la librería. No escribas HTML plano para botones, inputs, cards, modales, etc.
- Para interactividad ligera usa Alpine.js (`x-data`, `x-show`, `@click`…). No añadas jQuery ni otras librerías JS.
- Los componentes complejos de la librería ya traen su lógica en `uikit.js` (registrados vía `Alpine.data()`); no escribas JS propio para abrirlos/cerrarlos — usa los atributos `data-*-close` o los eventos custom documentados en `patrones.md`.
- Como usan Alpine, los componentes funcionan también en contenido insertado dinámicamente por HTMX (no hace falta re-inicializar nada tras un swap).
- Para requests parciales sin recargar página usa HTMX (`hx-get`, `hx-post`, `hx-target`…).
- El CSS está precompilado — no instales Tailwind en el proyecto consumidor.
- Nunca uses CDN en producción: uikit.js, Alpine y HTMX se sirven desde `{% static 'uikit/js/' %}`.

## Instalación rápida (resumen)

```bash
pip install -e /ruta/a/django-uikit
# o desde GitHub:
pip install git+https://github.com/brodriguezp09/django-uikit.git
```

Ver `setup.md` para la configuración completa de Django.
