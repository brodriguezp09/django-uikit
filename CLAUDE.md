# django-uikit — Referencia para Claude

Esta librería proporciona componentes UI estilo Shadcn/UI para Django, construidos con django-cotton y Tailwind CSS precompilado.

---

## Instalación

```bash
# Instalación local (desarrollo)
pip install -e /ruta/a/django-uikit

# Desde GitHub
pip install git+https://github.com/brodriguezp09/django-uikit.git
```

## Configuración Django (settings.py)

```python
INSTALLED_APPS = [
    ...
    "uikit",
    "django_cotton",
]

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": False,   # ← debe ser False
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
```

## CSS y JS en el template base

```html
{% load static %}
<link rel="stylesheet" href="{% static 'uikit/css/uikit.css' %}">

<!-- uikit.js (componentes Alpine de la librería) — DEBE ir antes que Alpine -->
<script defer src="{% static 'uikit/js/uikit.js' %}"></script>

<!-- Alpine.js (necesario para interactividad) — servido en local, sin CDN -->
<script defer src="{% static 'uikit/js/vendor/alpine.min.js' %}"></script>

<!-- HTMX (opcional, para requests parciales) — servido en local, sin CDN -->
<script src="{% static 'uikit/js/vendor/htmx.min.js' %}"></script>
```

**Importante:** `uikit.js` registra los componentes interactivos vía `Alpine.data()` en el evento `alpine:init`, por lo que debe cargarse **antes** que `alpine.min.js` (ambos con `defer` se ejecutan en orden).

---

## Convención de nombres (IMPORTANTE)

Los componentes se invocan con `<c-nombre>`. Cuando el nombre tiene varias palabras se usa guión en el HTML pero el fichero template usa guión bajo:

| HTML | Fichero |
|------|---------|
| `<c-card-header>` | `cotton/card_header.html` |
| `<c-icon.arrow-up>` | `cotton/icon/arrow_up.html` |
| `<c-tabs-list>` | `cotton/tabs_list.html` |

Los atributos extra (`class`, `id`, `hx-*`, `@click`, etc.) se propagan automáticamente al elemento raíz del componente mediante `{{ attrs }}`.

---

## Componentes disponibles

### Button

```html
<c-button>Texto</c-button>
<c-button variant="outline">Cancelar</c-button>
<c-button variant="destructive">Eliminar</c-button>
<c-button variant="ghost" size="sm">Ver más</c-button>
<c-button loading="true">Guardando…</c-button>
```

**Props:** `variant` (default · secondary · outline · ghost · destructive · link) · `size` (sm · md · lg · icon) · `type` (button · submit · reset) · `loading` (true/false)

---

### Badge

```html
<c-badge>Nuevo</c-badge>
<c-badge variant="secondary">Beta</c-badge>
<c-badge variant="destructive" size="sm">Error</c-badge>
```

**Props:** `variant` (default · secondary · outline · destructive · success · warning) · `size` (sm · md · lg)

---

### Alert

```html
<c-alert>
  <c-alert-title>Título</c-alert-title>
  <c-alert-description>Descripción del mensaje.</c-alert-description>
</c-alert>

<c-alert variant="destructive">
  <c-alert-title>Error</c-alert-title>
  <c-alert-description>Algo salió mal.</c-alert-description>
</c-alert>
```

**Props:** `variant` (default · destructive · success · warning)

---

### Card

```html
<c-card>
  <c-card-header>
    <c-card-title>Título</c-card-title>
    <c-card-description>Subtítulo opcional</c-card-description>
  </c-card-header>
  <c-card-content>
    Contenido principal.
  </c-card-content>
  <c-card-footer>
    <c-button>Acción</c-button>
  </c-card-footer>
</c-card>
```

---

### Input

```html
<c-input type="text" placeholder="Nombre" />
<c-input type="email" size="sm" error="true" />
<c-input type="password" />
```

**Props:** `type` · `size` (sm · md · lg) · `placeholder` · `error` (true/false)

Para inputs con icono o botón adjunto:

```html
<c-input-group>
  <c-input-addon><c-icon.search class="w-4 h-4" /></c-input-addon>
  <c-input-group-field type="text" placeholder="Buscar…" />
</c-input-group>

<c-input-group>
  <c-input-group-field type="url" placeholder="https://…" />
  <c-input-addon-button type="submit">Ir</c-input-addon-button>
</c-input-group>
```

---

### Select

```html
<c-select name="pais">
  <option value="">Elige un país</option>
  <option value="es">España</option>
  <option value="mx">México</option>
</c-select>
```

**Props:** `size` (sm · md · lg) · `error` (true/false)

---

### Textarea

```html
<c-textarea name="comentario" placeholder="Escribe aquí…" rows="6" />
```

**Props:** `size` · `rows` · `placeholder` · `error` (true/false)

---

### Checkbox

```html
<c-checkbox name="acepto" value="1">Acepto los términos</c-checkbox>
<c-checkbox name="activo" value="1" checked size="sm">Activo</c-checkbox>
```

---

### Switch

```html
<c-switch name="notificaciones" label="Recibir notificaciones" />
<c-switch name="activo" checked="true" color="emerald-500" label="Activo" />
```

**Props:** `name` · `value` · `checked` (true/false) · `label` · `color` (primary · destructive · emerald-500 · amber-500 · sky-500 · violet-500 · rose-500 · indigo-500) · `size` (sm · md · lg) · `disabled` (true/false)

---

### Avatar

```html
<c-avatar src="/media/foto.jpg" alt="Ana García" />
<c-avatar src="" alt="BG" size="lg" status="online" />
<c-avatar-group>
  <c-avatar src="/media/a.jpg" alt="A" />
  <c-avatar src="/media/b.jpg" alt="B" />
</c-avatar-group>
```

**Props:** `src` · `alt` · `size` (sm · md · lg) · `shape` (circle · square) · `status` (online · offline · away · busy)

---

### Spinner / Skeleton

```html
<c-spinner />
<c-spinner size="lg" color="primary" label="Cargando datos…" />

<c-skeleton class="h-4 w-48" />
<c-skeleton shape="circle" class="w-10 h-10" />
```

---

### Progress

```html
<c-progress value="65" />
<c-progress value="30" max="100" size="lg" color="destructive" label="Uso de disco" show_value="true" />
<c-progress indeterminate="true" />
```

---

### Tabs

```html
<c-tabs default="general">
  <c-tabs-list>
    <c-tab value="general">General</c-tab>
    <c-tab value="seguridad">Seguridad</c-tab>
  </c-tabs-list>
  <c-tabs-panel value="general">
    Contenido de General
  </c-tabs-panel>
  <c-tabs-panel value="seguridad">
    Contenido de Seguridad
  </c-tabs-panel>
</c-tabs>
```

**Props tabs:** `default` (valor inicial) · `variant` (line · pills)

---

### Dialog (modal)

```html
<c-dialog>
  <c-button slot="trigger">Abrir modal</c-button>
  <c-dialog-content>
    <c-dialog-header>
      <c-dialog-title>Confirmar acción</c-dialog-title>
      <c-dialog-description>Esta acción no se puede deshacer.</c-dialog-description>
    </c-dialog-header>
    <p>¿Estás seguro?</p>
    <c-dialog-footer>
      <c-button variant="outline" data-dialog-close>Cancelar</c-button>
      <c-button variant="destructive">Eliminar</c-button>
    </c-dialog-footer>
  </c-dialog-content>
</c-dialog>
```

**Props:** `size` (sm · md · lg · xl · full)

**Cerrar el dialog:** añade `data-dialog-close` a cualquier elemento interior (botones Cancelar, etc.). Para cierre programático (p. ej. tras un POST HTMX exitoso), lanza desde cualquier descendiente: `this.dispatchEvent(new CustomEvent('uikit-dialog-close', {bubbles: true}))`. Escape y click en el backdrop cierran siempre.

---

### Sheet (panel lateral)

```html
<c-sheet>
  <c-button slot="trigger">Abrir panel</c-button>
  <c-sheet-header>
    <c-sheet-title>Panel lateral</c-sheet-title>
  </c-sheet-header>
  <p>Contenido del panel.</p>
  <c-sheet-footer>
    <c-button>Guardar</c-button>
  </c-sheet-footer>
</c-sheet>
```

**Props:** `side` (right · left · top · bottom) · `size` (sm · md · lg)

**Cerrar el sheet:** usa `<c-sheet-close>Cancelar</c-sheet-close>`, o añade `data-sheet-close` a cualquier elemento interior, o lanza el evento `uikit-sheet-close` (con `bubbles: true`) desde un descendiente. Escape y click en el backdrop cierran siempre.

---

### Dropdown

```html
<c-dropdown>
  <c-button slot="trigger" variant="outline">
    Opciones <c-icon.chevron-down class="w-4 h-4 ml-1" />
  </c-button>
  <c-dropdown-label>Acciones</c-dropdown-label>
  <c-dropdown-item>Editar</c-dropdown-item>
  <c-dropdown-item>Duplicar</c-dropdown-item>
  <c-dropdown-separator />
  <c-dropdown-item class="text-destructive">Eliminar</c-dropdown-item>
</c-dropdown>
```

**Props dropdown:** `align` (start · end)

---

### Tooltip

```html
<c-tooltip text="Texto del tooltip">
  <c-button variant="ghost" size="icon"><c-icon.info class="w-4 h-4" /></c-button>
</c-tooltip>
```

**Props:** `text` · `position` (top · bottom · left · right)

---

### Table

```html
<c-table>
  <c-table-header>
    <c-table-row>
      <c-table-head>Nombre</c-table-head>
      <c-table-head>Email</c-table-head>
      <c-table-head>Estado</c-table-head>
    </c-table-row>
  </c-table-header>
  <c-table-body>
    {% for user in users %}
    <c-table-row>
      <c-table-cell>{{ user.name }}</c-table-cell>
      <c-table-cell>{{ user.email }}</c-table-cell>
      <c-table-cell><c-badge>Activo</c-badge></c-table-cell>
    </c-table-row>
    {% empty %}
    <c-table-empty colspan="3">No hay usuarios.</c-table-empty>
    {% endfor %}
  </c-table-body>
</c-table>
```

**Props table:** `striped` (true/false) · `size` (sm · md · lg)

---

### Pagination

```python
# views.py
from django.core.paginator import Paginator

def mi_vista(request):
    qs = MiModelo.objects.all()
    paginator = Paginator(qs, 25)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "mi_template.html", {"page_obj": page_obj})
```

```html
<c-pagination :page_obj="page_obj" base_url="?page=" align="center">
  Página {{ page_obj.number }} de {{ page_obj.paginator.num_pages }}
</c-pagination>
```

**Props:** `base_url` · `size` (sm · md · lg) · `align` (left · center · right)

---

### Calendar

Calendario mensual con datos por día (heatmap), días cliqueables/no cliqueables y tooltip con detalle al hacer hover (con retardo).

```python
# views.py — dict con clave ISO "YYYY-MM-DD"; todos los campos son opcionales
def mi_vista(request):
    dias = {
        "2026-06-12": {
            "value": 3,                      # nº que pinta la escala de color
            "label": "3 asuntos propios",    # título del tooltip
            "detail": "Ana, Luis, Marta",    # detalle del tooltip
            "clickable": True,               # override del default por día
            "url": "/dia/2026-06-12/",       # si existe, el click navega aquí
        },
        "2026-06-13": {"clickable": False},  # día deshabilitado (otro color)
    }
    return render(request, "t.html", {"dias": dias})
```

```html
<c-calendar :days="dias" />

<c-calendar :days="dias"
            year="2026" month="6"
            max="5"
            clickable_default="true"
            @uikit-calendar-nav="window.location = '?year=' + $event.detail.year + '&month=' + $event.detail.month"
            @uikit-calendar-day="alert($event.detail.date)" />
```

**Props:** `:days` (dict por fecha ISO) · `year` / `month` (vacío = mes en curso) · `max` (valor que satura la escala de color; vacío = máximo de los datos) · `clickable_default` (true/false, default false) · `nav` (true/false, muestra flechas ←→) · `title` (sustituye "Mes Año")

**Diseño:** celdas-botón cuadradas con borde y radio 4 px dentro de una card con cabecera ("Mes *Año*", año en mono apagado). Días de la semana con letra única (L M X J V S D). Los días con datos llevan fondo tintado, texto coloreado y un punto indicador de 5 px.

**Escala de color:** 4 niveles proporcionales a `value/max` — niveles 1-2 en `--warning` (ámbar) y 3-4 en `--destructive` (clases `cal-heat-1..4`). El token `--warning` es nuevo en el tema (claro: `38 92% 50%` · oscuro: `43 96% 56%`) y se puede sobreescribir como cualquier otro. Los días no cliqueables: si tienen datos usan `cal-day-off` (apagado, el tooltip sigue funcionando); si no, son `<button disabled>` con cursor not-allowed. El día de hoy lleva borde `--primary` (`cal-today`).

**Eventos:** `uikit-calendar-day` (`detail: {date}`, click en día cliqueable sin `url`) · `uikit-calendar-nav` (`detail: {year, month}`, flechas de navegación — conéctalo a querystring o HTMX). Si el día tiene `url`, el click navega directamente.

**Tooltip:** aparece ~350 ms después de posar el cursor sobre un día con `label`; muestra `label` y `detail`.

---

### Breadcrumb

```html
<c-breadcrumb>
  <c-breadcrumb-item href="/">Inicio</c-breadcrumb-item>
  <c-breadcrumb-item href="/productos/">Productos</c-breadcrumb-item>
  <c-breadcrumb-item>Zapatillas</c-breadcrumb-item>
</c-breadcrumb>
```

---

### Form helpers

```html
<!-- Formulario Django automático (renderiza todos los campos) -->
<c-form-django :form="form" action="/guardar/" method="post">
  <c-button type="submit">Guardar</c-button>
</c-form-django>

<!-- O campo a campo con control total -->
<form method="post">
  {% csrf_token %}
  <c-form>
    <c-form-section title="Datos personales" description="Información básica del usuario.">
      <c-form-field label="Nombre" :field="form.nombre" />
      <c-form-field label="Email" :field="form.email" />
    </c-form-section>
    <c-button type="submit">Guardar</c-button>
  </c-form>
</form>
```

---

### Empty state

```html
<c-empty-state>
  <c-icon.inbox class="w-10 h-10 text-muted-foreground" slot="icon" />
  <span slot="title">No hay resultados</span>
  <span slot="description">Prueba con otros filtros.</span>
  <c-button slot="action">Limpiar filtros</c-button>
</c-empty-state>
```

---

### Icons

Los iconos son SVGs Lucide (licencia ISC). Se usan con `<c-icon.nombre>`.

```html
<c-icon.check class="w-5 h-5" />
<c-icon.alert-circle class="w-5 h-5 text-destructive" />
<c-icon.loader-2 class="w-4 h-4 animate-spin" />
<c-icon.check class="w-5 h-5" stroke-width="1.5" />
```

- Tamaño: `w-*` / `h-*` (Tailwind)
- Color: `text-*` (hereda de `currentColor`)
- Grosor: `stroke-width="1"` … `"3"`

**Iconos disponibles:**

Flechas: `arrow-up` · `arrow-down` · `arrow-left` · `arrow-right` · `arrow-up-right` · `arrow-down-left` · `chevron-up` · `chevron-down` · `chevron-left` · `chevron-right` · `corner-up-left` · `corner-down-right` · `undo-2` · `redo-2` · `move`

Acciones: `plus` · `minus` · `x` · `check` · `pencil` · `trash-2` · `copy` · `download` · `upload` · `share` · `share-2` · `link` · `link-2` · `external-link` · `search` · `filter` · `sort-asc` · `sort-desc` · `refresh-cw` · `rotate-ccw` · `zoom-in` · `zoom-out` · `lock` · `unlock` · `bookmark` · `bookmark-check` · `star` · `heart` · `flag`

Comunicación: `mail` · `mail-open` · `message-square` · `message-circle` · `phone` · `send` · `bell` · `bell-off` · `at-sign`

Ficheros: `file` · `file-text` · `file-plus` · `file-x` · `folder` · `folder-open` · `clipboard` · `clipboard-check` · `database` · `hard-drive` · `image` · `video` · `music` · `package`

Usuarios: `user` · `users` · `user-plus` · `user-minus` · `user-check` · `user-x` · `log-out`

Estado: `shield` · `shield-check` · `check-circle` · `check-circle-2` · `x-circle` · `x-circle-2` · `alert-circle` · `alert-triangle` · `info` · `thumbs-up` · `thumbs-down` · `help-circle` · `loader` · `loader-2` · `clock` · `calendar-check` · `zap`

Layout: `layout` · `layout-grid` · `columns` · `rows` · `sidebar-left` · `list` · `align-left` · `align-center` · `maximize` · `minimize` · `grip-vertical` · `menu` · `more-horizontal` · `more-vertical`

Tipografía: `bold` · `italic` · `underline`

Comercio: `shopping-cart` · `shopping-bag` · `credit-card` · `dollar-sign` · `tag` · `truck`

Geo: `globe` · `map-pin`

Gráficos: `bar-chart` · `bar-chart-2` · `pie-chart` · `trending-up` · `trending-down` · `activity`

Dev: `code` · `code-2` · `terminal` · `git-branch` · `git-commit` · `github` · `cpu` · `wifi` · `bluetooth`

UI: `eye` · `eye-off` · `settings` · `sun` · `moon`

---

## Patrones frecuentes

### Tabla con búsqueda, filtro y paginación (HTMX)

```html
<form hx-get="{% url 'mi-lista' %}" hx-target="#tabla" hx-trigger="input delay:300ms, change">
  <c-input-group>
    <c-input-addon><c-icon.search class="w-4 h-4" /></c-input-addon>
    <c-input-group-field type="search" name="q" placeholder="Buscar…" value="{{ request.GET.q }}" />
  </c-input-group>
</form>

<div id="tabla">
  <c-table striped="true">
    ...
  </c-table>
  <c-pagination :page_obj="page_obj" />
</div>
```

### Formulario en modal

```html
<c-dialog>
  <c-button slot="trigger">Nuevo registro</c-button>
  <c-dialog-content size="lg">
    <c-dialog-header>
      <c-dialog-title>Crear registro</c-dialog-title>
    </c-dialog-header>
    <form method="post" hx-post="{% url 'crear' %}" hx-target="#lista" hx-swap="outerHTML">
      {% csrf_token %}
      <c-form-django :form="form" />
      <c-dialog-footer>
        <c-button variant="outline" data-dialog-close>Cancelar</c-button>
        <c-button type="submit">Guardar</c-button>
      </c-dialog-footer>
    </form>
  </c-dialog-content>
</c-dialog>
```

### Card de estadísticas

```html
<c-card>
  <c-card-content class="pt-6">
    <div class="flex items-center justify-between">
      <div>
        <p class="text-sm text-muted-foreground">Usuarios activos</p>
        <p class="text-2xl font-bold">1.284</p>
      </div>
      <c-icon.users class="w-8 h-8 text-muted-foreground" />
    </div>
    <p class="text-xs text-muted-foreground mt-2">
      <c-icon.trending-up class="w-3 h-3 inline text-emerald-500" /> +12% respecto al mes anterior
    </p>
  </c-card-content>
</c-card>
```

---

## Notas técnicas

- Los componentes requieren **Alpine.js** para toda la interactividad (modales, dropdowns, tabs, tooltips, switches…).
- Los componentes interactivos complejos (dialog, sheet, dropdown, menubar, nav-menu, sidebar, datepicker, toasts, rich-textarea, table-expand-row) están registrados como `Alpine.data()` en `uikit/js/uikit.js` — ese fichero debe cargarse antes que `alpine.min.js`. Al usar Alpine, funcionan también en contenido insertado dinámicamente por HTMX.
- El CSS está precompilado en `uikit/css/uikit.css`. No es necesario tener Tailwind instalado en el proyecto consumidor.
- Los custom properties CSS (ej. `hsl(var(--primary))`) permiten tematización. Se pueden sobreescribir en el `:root` del proyecto.
- `django_cotton` debe aparecer en `INSTALLED_APPS` y el loader de Cotton debe ir **antes** del loader estándar de Django en `TEMPLATES`.
- La paginación usa `page_obj` de `django.core.paginator.Paginator` directamente — no necesita lógica extra en la vista.
