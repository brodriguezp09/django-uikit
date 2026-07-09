# Patrones de UI — Recetas habituales

## Layout con sidebar

```html
{% extends "base.html" %}
{% block body %}
<div style="display:flex; height:100vh">

  {# id (opcional): clave estable para que el estado colapsado persista en localStorage #}
  <c-sidebar id="main-nav">
    <c-sidebar-header>
      <span class="font-semibold">Mi App</span>
    </c-sidebar-header>
    <c-sidebar-content>
      <c-sidebar-group>
        <c-sidebar-menu>
          <c-sidebar-menu-item>
            <c-sidebar-menu-link href="{% url 'dashboard' %}">
              <c-icon.layout class="w-4 h-4" /> Dashboard
            </c-sidebar-menu-link>
          </c-sidebar-menu-item>
          <c-sidebar-menu-item>
            <c-sidebar-menu-link href="{% url 'users' %}">
              <c-icon.users class="w-4 h-4" /> Usuarios
            </c-sidebar-menu-link>
          </c-sidebar-menu-item>
        </c-sidebar-menu>
      </c-sidebar-group>
    </c-sidebar-content>
    <c-sidebar-footer>
      <c-avatar src="{{ request.user.avatar }}" alt="{{ request.user.get_full_name }}" size="sm" />
      <span class="text-sm">{{ request.user.get_full_name }}</span>
    </c-sidebar-footer>
  </c-sidebar>

  <main style="flex:1; overflow-y:auto; padding:2rem">
    {% block content %}{% endblock %}
  </main>

</div>
{% endblock %}
```

---

## Listado con búsqueda, filtros y paginación (HTMX)

### Vista Django
```python
from django.core.paginator import Paginator

def user_list(request):
    qs = User.objects.all()
    q = request.GET.get("q", "")
    if q:
        qs = qs.filter(name__icontains=q)
    paginator = Paginator(qs, 25)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "users/list.html", {"page_obj": page_obj, "q": q})
```

### Template
```html
<!-- Barra de búsqueda — HTMX recarga solo #tabla -->
<form hx-get="{% url 'user-list' %}" hx-target="#tabla" hx-trigger="input delay:300ms, change">
  <c-input-group>
    <c-input-addon><c-icon.search class="w-4 h-4" /></c-input-addon>
    <c-input-group-field type="search" name="q" placeholder="Buscar…" value="{{ q }}" />
  </c-input-group>
</form>

<div id="tabla">
  <c-table striped="true">
    <c-table-header>
      <c-table-row>
        <c-table-head>Nombre</c-table-head>
        <c-table-head>Email</c-table-head>
        <c-table-head>Estado</c-table-head>
        <c-table-head></c-table-head>
      </c-table-row>
    </c-table-header>
    <c-table-body>
      {% for user in page_obj %}
      <c-table-row>
        <c-table-cell>{{ user.get_full_name }}</c-table-cell>
        <c-table-cell>{{ user.email }}</c-table-cell>
        <c-table-cell><c-badge variant="success">Activo</c-badge></c-table-cell>
        <c-table-cell>
          <c-dropdown align="end">
            <c-button slot="trigger" variant="ghost" size="icon">
              <c-icon.more-horizontal class="w-4 h-4" />
            </c-button>
            <c-dropdown-item>Editar</c-dropdown-item>
            <c-dropdown-separator />
            <c-dropdown-item class="text-destructive">Eliminar</c-dropdown-item>
          </c-dropdown>
        </c-table-cell>
      </c-table-row>
      {% empty %}
      <c-table-empty colspan="4">No hay resultados para "{{ q }}".</c-table-empty>
      {% endfor %}
    </c-table-body>
  </c-table>

  <div class="mt-4">
    <c-pagination :page_obj="page_obj" base_url="?q={{ q }}&page=" align="center" />
  </div>
</div>
```

---

## Formulario de creación en modal (HTMX)

```html
<!-- Botón que abre el modal -->
<c-dialog>
  <c-button slot="trigger">
    <c-icon.plus class="w-4 h-4 mr-1" /> Nuevo usuario
  </c-button>
  <c-dialog-content size="lg">
    <c-dialog-header>
      <c-dialog-title>Crear usuario</c-dialog-title>
      <c-dialog-description>Rellena los datos del nuevo usuario.</c-dialog-description>
    </c-dialog-header>

    <form hx-post="{% url 'user-create' %}"
          hx-target="#tabla"
          hx-swap="outerHTML"
          hx-on::after-request="if(event.detail.successful) this.dispatchEvent(new CustomEvent('uikit-dialog-close', {bubbles: true}))">
      {% csrf_token %}
      <c-form>
        <c-form-field label="Nombre" :field="form.nombre" />
        <c-form-field label="Email" :field="form.email" />
        <c-form-field label="Rol" :field="form.rol" />
      </c-form>
      <c-dialog-footer>
        <c-button variant="outline" type="button" data-dialog-close>Cancelar</c-button>
        <c-button type="submit">Crear usuario</c-button>
      </c-dialog-footer>
    </form>

  </c-dialog-content>
</c-dialog>
```

### Cómo cerrar un dialog / sheet (referencia)

Hay tres mecanismos, todos sin escribir JS propio:

1. **Atributo `data-dialog-close`** (o `data-sheet-close`) en cualquier elemento dentro del modal — botones "Cancelar", iconos, etc. El componente lo detecta por delegación de eventos.
2. **Evento custom** para cierre programático (p. ej. tras un request HTMX exitoso): cualquier descendiente puede lanzar `uikit-dialog-close` / `uikit-sheet-close` con `bubbles: true`:
   ```html
   hx-on::after-request="if(event.detail.successful) this.dispatchEvent(new CustomEvent('uikit-dialog-close', {bubbles: true}))"
   ```
3. **Escape / click en backdrop** — funcionan siempre por defecto.

No uses internals de Alpine (`__x`, `_x_dataStack`, `$data.open`) — no son API pública y `open` ya no existe (el estado interno es `state`).

---

## Dashboard con cards de estadísticas

```html
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">

  <c-card>
    <c-card-content class="pt-6">
      <div class="flex items-center justify-between">
        <div>
          <p class="text-sm text-muted-foreground">Usuarios activos</p>
          <p class="text-2xl font-bold">{{ stats.active_users }}</p>
        </div>
        <c-icon.users class="w-8 h-8 text-muted-foreground" />
      </div>
      <p class="text-xs text-muted-foreground mt-2">
        <c-icon.trending-up class="w-3 h-3 inline text-emerald-500" />
        +12% respecto al mes anterior
      </p>
    </c-card-content>
  </c-card>

  <c-card>
    <c-card-content class="pt-6">
      <div class="flex items-center justify-between">
        <div>
          <p class="text-sm text-muted-foreground">Ingresos</p>
          <p class="text-2xl font-bold">{{ stats.revenue|floatformat:0 }} €</p>
        </div>
        <c-icon.dollar-sign class="w-8 h-8 text-muted-foreground" />
      </div>
      <p class="text-xs text-muted-foreground mt-2">
        <c-icon.trending-down class="w-3 h-3 inline text-destructive" />
        -3% respecto al mes anterior
      </p>
    </c-card-content>
  </c-card>

</div>
```

---

## Página de detalle con tabs

```html
<c-card>
  <c-card-header>
    <div class="flex items-center gap-3">
      <c-avatar src="{{ user.avatar }}" alt="{{ user.get_full_name }}" size="lg" />
      <div>
        <c-card-title>{{ user.get_full_name }}</c-card-title>
        <c-card-description>{{ user.email }}</c-card-description>
      </div>
    </div>
  </c-card-header>

  <c-card-content>
    <c-tabs default="perfil">
      <c-tabs-list>
        <c-tab value="perfil">Perfil</c-tab>
        <c-tab value="actividad">Actividad</c-tab>
        <c-tab value="seguridad">Seguridad</c-tab>
      </c-tabs-list>

      <c-tabs-panel value="perfil">
        <form method="post">
          {% csrf_token %}
          <c-form>
            <c-form-field label="Nombre" :field="form.nombre" />
            <c-form-field label="Email" :field="form.email" />
          </c-form>
          <c-button type="submit" class="mt-4">Guardar cambios</c-button>
        </form>
      </c-tabs-panel>

      <c-tabs-panel value="actividad">
        <!-- listado de actividad -->
      </c-tabs-panel>

      <c-tabs-panel value="seguridad">
        <!-- cambio de contraseña -->
      </c-tabs-panel>
    </c-tabs>
  </c-card-content>
</c-card>
```

---

## Confirmación de borrado

```html
<c-dialog>
  <c-button slot="trigger" variant="destructive" size="sm">
    <c-icon.trash-2 class="w-4 h-4 mr-1" /> Eliminar
  </c-button>
  <c-dialog-content size="sm">
    <c-dialog-header>
      <c-dialog-title>¿Eliminar este registro?</c-dialog-title>
      <c-dialog-description>Esta acción no se puede deshacer.</c-dialog-description>
    </c-dialog-header>
    <c-dialog-footer>
      <c-button variant="outline" data-dialog-close>Cancelar</c-button>
      <form method="post" action="{% url 'user-delete' user.pk %}">
        {% csrf_token %}
        <c-button type="submit" variant="destructive">Eliminar</c-button>
      </form>
    </c-dialog-footer>
  </c-dialog-content>
</c-dialog>
```

---

## Calendario de equipo (ausencias / asuntos propios)

Heatmap mensual con detalle por día en tooltip y navegación de meses por querystring.

### Vista Django
```python
def calendario_ausencias(request):
    import datetime
    today = datetime.date.today()
    year = int(request.GET.get("year", today.year))
    month = int(request.GET.get("month", today.month))

    dias = {}
    qs = Ausencia.objects.filter(fecha__year=year, fecha__month=month)
    for fecha, grupo in groupby_fecha(qs):  # agrupa por día
        dias[fecha.isoformat()] = {
            "value": len(grupo),
            "label": f"{len(grupo)} ausencias",
            "detail": ", ".join(a.empleado.nombre for a in grupo),
            "url": f"/ausencias/{fecha.isoformat()}/",
        }
    # fines de semana no cliqueables
    import calendar as cal
    for week in cal.Calendar().monthdatescalendar(year, month):
        for d in week:
            if d.month == month and d.weekday() >= 5:
                dias.setdefault(d.isoformat(), {})["clickable"] = False

    return render(request, "ausencias.html", {"dias": dias, "year": year, "month": month})
```

### Template
```html
<c-calendar :days="dias"
            year="{{ year }}" month="{{ month }}"
            clickable_default="true"
            @uikit-calendar-nav="window.location = '?year=' + $event.detail.year + '&month=' + $event.detail.month" />
```

Notas: la clave del dict SIEMPRE en ISO `YYYY-MM-DD`. `value` pinta la escala de color
(saturación en `max`, o en el máximo de los datos si no se pasa). Si un día tiene `url`,
el click navega; si no, emite `uikit-calendar-day` con la fecha (capturable también con
HTMX: `hx-on:uikit-calendar-day="..."`).

---

## Estado vacío

```html
{% if not object_list %}
<c-empty-state>
  <c-icon.inbox class="w-10 h-10 text-muted-foreground" slot="icon" />
  <span slot="title">No hay registros</span>
  <span slot="description">Crea el primero para empezar.</span>
  <c-button slot="action">
    <c-icon.plus class="w-4 h-4 mr-1" /> Crear registro
  </c-button>
</c-empty-state>
{% endif %}
```

---

## Loading con HTMX

Muestra un spinner mientras HTMX hace una petición:

```html
<div hx-get="{% url 'data' %}" hx-trigger="load">
  <span class="htmx-indicator">
    <c-spinner size="sm" label="Cargando…" />
  </span>
</div>
```
