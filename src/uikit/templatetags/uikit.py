"""
uikit template filters — {% load uikit %}

Centralises component variant/size class strings so that:
  1. button.html (and future components) produce clean, single-line class attrs.
  2. Tailwind's content scanner picks up every class from this .py file,
     since tailwind.config.js includes src/uikit/templatetags/*.py.
"""
from django import template

register = template.Library()

# ── Button ────────────────────────────────────────────────────────────────────

_BUTTON_VARIANTS: dict[str, str] = {
    "default":     "bg-primary text-primary-foreground hover:bg-primary/90",
    "secondary":   "bg-secondary text-secondary-foreground hover:bg-secondary/80",
    "destructive": "bg-destructive text-destructive-foreground hover:bg-destructive/90",
    "outline":     "border border-input bg-background hover:bg-accent hover:text-accent-foreground",
    "ghost":       "hover:bg-accent hover:text-accent-foreground",
    "link":        "text-primary underline-offset-4 hover:underline",
}

_BUTTON_SIZES: dict[str, str] = {
    "sm": "h-9 px-3 text-xs",
    "md": "h-10 px-4 py-2",
    "lg": "h-11 px-8 text-base",
}

_BUTTON_BASE = (
    "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md "
    "text-sm font-medium ring-offset-background transition-colors "
    "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring "
    "focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50"
)


@register.filter
def button_classes(variant: str, size: str = "md") -> str:
    """
    Usage: {{ variant|button_classes:size }}
    Returns the full class string for the given variant + size.
    """
    vc = _BUTTON_VARIANTS.get(variant, _BUTTON_VARIANTS["default"])
    sc = _BUTTON_SIZES.get(size, _BUTTON_SIZES["md"])
    return f"{_BUTTON_BASE} {vc} {sc}"


# ── Input ─────────────────────────────────────────────────────────────────────

_INPUT_SIZES: dict[str, str] = {
    "sm": "h-8 px-2 py-1 text-xs",
    "md": "h-10 px-3 py-2 text-sm",
    "lg": "h-11 px-4 py-3 text-base",
}

_INPUT_BASE = (
    "flex w-full rounded-md border border-input bg-background "
    "ring-offset-background "
    "file:border-0 file:bg-transparent file:text-sm file:font-medium "
    "placeholder:text-muted-foreground "
    "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring "
    "focus-visible:ring-offset-2 "
    "disabled:cursor-not-allowed disabled:opacity-50"
)

_INPUT_ERROR = "border-destructive focus-visible:ring-destructive"


@register.filter
def input_classes(size: str, error: str = "false") -> str:
    """
    Usage: {{ size|input_classes }}
           {{ size|input_classes:"true" }}   ← estado error
    """
    sc = _INPUT_SIZES.get(size, _INPUT_SIZES["md"])
    ec = _INPUT_ERROR if error == "true" else ""
    parts = [_INPUT_BASE, sc]
    if ec:
        parts.append(ec)
    return " ".join(parts)


# ── Select ────────────────────────────────────────────────────────────────────

_SELECT_SIZES: dict[str, str] = {
    "sm": "h-8 pl-2 pr-8 text-xs",
    "md": "h-10 pl-3 pr-8 text-sm",
    "lg": "h-11 pl-4 pr-8 text-base",
}

_SELECT_BASE = (
    "flex w-full rounded-md border border-input bg-background "
    "appearance-none cursor-pointer "
    "ring-offset-background "
    "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring "
    "focus-visible:ring-offset-2 "
    "disabled:cursor-not-allowed disabled:opacity-50"
)


@register.filter
def select_classes(size: str, error: str = "false") -> str:
    """Usage: {{ size|select_classes }}  /  {{ size|select_classes:"true" }}"""
    sc = _SELECT_SIZES.get(size, _SELECT_SIZES["md"])
    ec = _INPUT_ERROR if error == "true" else ""
    parts = [_SELECT_BASE, sc]
    if ec:
        parts.append(ec)
    return " ".join(parts)


# ── Textarea ──────────────────────────────────────────────────────────────────

_TEXTAREA_SIZES: dict[str, str] = {
    "sm": "px-2 py-1 text-xs min-h-[60px]",
    "md": "px-3 py-2 text-sm min-h-[80px]",
    "lg": "px-4 py-3 text-base min-h-[100px]",
}

_TEXTAREA_BASE = (
    "flex w-full rounded-md border border-input bg-background "
    "ring-offset-background resize-y "
    "placeholder:text-muted-foreground "
    "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring "
    "focus-visible:ring-offset-2 "
    "disabled:cursor-not-allowed disabled:opacity-50"
)


@register.filter
def textarea_classes(size: str, error: str = "false") -> str:
    """Usage: {{ size|textarea_classes }}  /  {{ size|textarea_classes:"true" }}"""
    sc = _TEXTAREA_SIZES.get(size, _TEXTAREA_SIZES["md"])
    ec = _INPUT_ERROR if error == "true" else ""
    parts = [_TEXTAREA_BASE, sc]
    if ec:
        parts.append(ec)
    return " ".join(parts)


# ── Helpers ───────────────────────────────────────────────────────────────────

import uuid as _uuid


@register.simple_tag
def uid(prefix: str = "uikit") -> str:
    """Generate a unique element ID.  Usage: {% uid as editor_id %}"""
    return f"{prefix}-{_uuid.uuid4().hex[:8]}"


# ── Checkbox / Radio ──────────────────────────────────────────────────────────

_CONTROL_SIZES: dict[str, str] = {
    "sm": "w-3.5 h-3.5",
    "md": "w-4 h-4",
    "lg": "w-5 h-5",
}


@register.filter
def control_size(size: str) -> str:
    """Returns width/height classes for checkbox and radio wrappers.
    Usage: {{ size|control_size }}
    Tailwind classes kept here so the scanner picks them up:
    w-3.5 h-3.5 w-4 h-4 w-5 h-5
    """
    return _CONTROL_SIZES.get(size, _CONTROL_SIZES["md"])


# ── Alert ─────────────────────────────────────────────────────────────────────

_ALERT_BASE = (
    "relative w-full rounded-lg border p-4 flex items-start gap-3 text-sm"
)

_ALERT_VARIANTS: dict[str, str] = {
    "default":     "bg-background text-foreground border-border",
    "success":     "border-green-500/40 bg-green-50 text-green-800 dark:border-green-500/30 dark:bg-green-900/20 dark:text-green-300",
    "destructive": "border-destructive/50 bg-destructive/10 text-destructive dark:border-destructive/40",
    "warning":     "border-yellow-500/40 bg-yellow-50 text-yellow-800 dark:border-yellow-500/30 dark:bg-yellow-900/20 dark:text-yellow-300",
    "info":        "border-blue-500/40 bg-blue-50 text-blue-800 dark:border-blue-500/30 dark:bg-blue-900/20 dark:text-blue-300",
}


@register.filter
def alert_classes(variant: str) -> str:
    """Usage: {{ variant|alert_classes }}
    Tailwind classes kept here so scanner picks them up:
    border-green-500/40 bg-green-50 text-green-800 dark:border-green-500/30 dark:bg-green-900/20 dark:text-green-300
    border-destructive/50 bg-destructive/10 text-destructive dark:border-destructive/40
    border-yellow-500/40 bg-yellow-50 text-yellow-800 dark:border-yellow-500/30 dark:bg-yellow-900/20 dark:text-yellow-300
    border-blue-500/40 bg-blue-50 text-blue-800 dark:border-blue-500/30 dark:bg-blue-900/20 dark:text-blue-300
    """
    vc = _ALERT_VARIANTS.get(variant, _ALERT_VARIANTS["default"])
    return f"{_ALERT_BASE} {vc}"


# ── Toast (Django messages) ───────────────────────────────────────────────────

_TOAST_TAG_MAP: dict[str, str] = {
    "debug":   "default",
    "info":    "info",
    "success": "success",
    "warning": "warning",
    "error":   "destructive",
}

_TOAST_BASE = (
    "toast-item relative w-full rounded-lg border px-4 py-3.5 flex items-start gap-3 "
    "text-sm shadow-lg"
)


@register.filter
def toast_classes(tags: str) -> str:
    """Map Django message.tags string to toast class string.
    Usage: {{ message.tags|toast_classes }}
    Tailwind classes kept here for scanner:
    border-green-500/40 bg-green-50 text-green-800 dark:border-green-500/30 dark:bg-green-900/20 dark:text-green-300
    border-destructive/50 bg-destructive/10 text-destructive dark:border-destructive/40
    border-yellow-500/40 bg-yellow-50 text-yellow-800 dark:border-yellow-500/30 dark:bg-yellow-900/20 dark:text-yellow-300
    border-blue-500/40 bg-blue-50 text-blue-800 dark:border-blue-500/30 dark:bg-blue-900/20 dark:text-blue-300
    bg-background text-foreground border-border
    """
    # tags is a space-separated string like "success" or "messages success"
    tag = tags.strip().split()[-1] if tags and tags.strip() else "info"
    variant = _TOAST_TAG_MAP.get(tag, "info")
    vc = _ALERT_VARIANTS.get(variant, _ALERT_VARIANTS["default"])
    return f"{_TOAST_BASE} {vc}"


# ── Datepicker JS class anchor (Tailwind scanner) ─────────────────────────────
# Classes used in JS-generated HTML inside datepicker.html.
# Listed here (in a scanned .py file) so Tailwind includes them.
# w-[280px] p-2 grid grid-cols-7 gap-0.5 mb-1 mb-2 px-1 p-1.5 h-8
# hover:bg-primary/90 hover:bg-accent/80 bg-primary text-primary-foreground
# bg-accent text-accent-foreground font-semibold hover:bg-accent font-medium
# py-1 text-center text-xs text-muted-foreground text-foreground
# flex items-center justify-between transition-colors rounded-md hover:text-foreground


# ── Dropdown JS class anchor (Tailwind scanner) ───────────────────────────────
# Classes toggled by JS in dropdown.html; listed here for the content scanner.
# dd-open dd-closing


# ── Dialog ────────────────────────────────────────────────────────────────────

_DIALOG_SIZES: dict[str, str] = {
    "sm":   "w-full max-w-sm",
    "md":   "w-full max-w-md",
    "lg":   "w-full max-w-lg",
    "xl":   "w-full max-w-xl",
    "2xl":  "w-full max-w-2xl",
    "full": "w-full max-w-full m-4",
}


@register.filter
def dialog_size(size: str) -> str:
    """Usage: {{ size|dialog_size }}
    Tailwind width classes:
    w-full max-w-sm max-w-md max-w-lg max-w-xl max-w-2xl max-w-full m-4
    """
    return _DIALOG_SIZES.get(size, _DIALOG_SIZES["md"])


# ── Pagination ────────────────────────────────────────────────────────────────

_PAGINATION_ITEM_SIZES: dict[str, str] = {
    "sm": "h-8 w-8 text-xs",
    "md": "h-9 w-9 text-sm",
    "lg": "h-10 w-10 text-base",
}

_PAGINATION_NAV_SIZES: dict[str, str] = {
    "sm": "h-8 px-2.5 text-xs",
    "md": "h-9 px-3 text-sm",
    "lg": "h-10 px-4 text-base",
}


@register.filter
def pagination_item_size(size: str) -> str:
    """Square page-number button size classes.
    Tailwind anchor: h-8 w-8 text-xs  h-9 w-9 text-sm  h-10 w-10 text-base
    """
    return _PAGINATION_ITEM_SIZES.get(size, _PAGINATION_ITEM_SIZES["md"])


@register.filter
def pagination_nav_size(size: str) -> str:
    """Prev/Next button size classes.
    Tailwind anchor: h-8 px-2.5 text-xs  h-9 px-3 text-sm  h-10 px-4 text-base
    """
    return _PAGINATION_NAV_SIZES.get(size, _PAGINATION_NAV_SIZES["md"])


@register.filter
def elided_page_range(page_obj, on_each_side: int = 2):
    """Return an elided page range for the given Page object.
    Yields integers and the ELLIPSIS sentinel for gaps.
    Usage: {% for i in page_obj|elided_page_range %}
    """
    try:
        return page_obj.paginator.get_elided_page_range(
            page_obj.number, on_each_side=on_each_side, on_ends=1
        )
    except AttributeError:
        return page_obj.paginator.page_range


@register.filter
def is_ellipsis(value) -> bool:
    """Return True when a pagination item is the ellipsis sentinel.
    Usage: {% if i|is_ellipsis %}
    """
    from django.core.paginator import Paginator
    return value == Paginator.ELLIPSIS


# ── Sheet ─────────────────────────────────────────────────────────────────────

# Position/dimension classes for panel per side
_SHEET_PANEL_SIDE: dict[str, str] = {
    "right":  "top-0 right-0 h-full",
    "left":   "top-0 left-0 h-full",
    "top":    "top-0 left-0 right-0 w-full",
    "bottom": "bottom-0 left-0 right-0 w-full",
}

# Width (left/right) or height (top/bottom) per size
_SHEET_SIZES: dict[str, dict[str, str]] = {
    "right": {"sm": "w-72", "md": "w-96", "lg": "w-[540px]", "xl": "w-[720px]", "full": "w-full"},
    "left":  {"sm": "w-72", "md": "w-96", "lg": "w-[540px]", "xl": "w-[720px]", "full": "w-full"},
    "top":    {"sm": "h-48", "md": "h-72", "lg": "h-[450px]", "xl": "h-[600px]", "full": "h-full"},
    "bottom": {"sm": "h-48", "md": "h-72", "lg": "h-[450px]", "xl": "h-[600px]", "full": "h-full"},
}


@register.filter
def sheet_panel_side(side: str) -> str:
    """Position classes for the sheet panel.
    Tailwind anchor: top-0 right-0 left-0 bottom-0 h-full w-full
    """
    return _SHEET_PANEL_SIDE.get(side, _SHEET_PANEL_SIDE["right"])


@register.filter
def sheet_size(size: str, side: str = "right") -> str:
    """Width/height class for the sheet panel.
    Tailwind anchor: w-72 w-96 w-[540px] w-[720px] h-48 h-72 h-[450px] h-[600px]
    """
    sizes = _SHEET_SIZES.get(side, _SHEET_SIZES["right"])
    return sizes.get(size, sizes["md"])

# ── Form filters ──────────────────────────────────────────────────────────────

@register.filter
def split(value, delimiter=","):
    """Split a string by delimiter, stripping whitespace."""
    return [s.strip() for s in str(value).split(delimiter)]


@register.filter
def render_widget(bound_field):
    """Render a Django BoundField with UIKit input styling."""
    from django.utils.safestring import mark_safe
    try:
        from django.forms.widgets import (
            TextInput, EmailInput, PasswordInput, NumberInput, URLInput,
            DateInput, TimeInput, DateTimeInput, Textarea, Select,
            CheckboxInput, FileInput, HiddenInput, SelectMultiple,
        )
    except ImportError:
        return bound_field

    w = bound_field.field.widget
    has_error = bool(bound_field.errors)
    err = " border-destructive focus-visible:ring-destructive" if has_error else ""

    base = (
        "flex h-9 w-full rounded-md border border-input bg-transparent "
        "px-3 py-1 text-sm shadow-sm transition-colors "
        "placeholder:text-muted-foreground focus-visible:outline-none "
        "focus-visible:ring-1 focus-visible:ring-ring "
        "disabled:cursor-not-allowed disabled:opacity-50"
    )

    if isinstance(w, HiddenInput):
        return mark_safe(bound_field.as_widget())
    elif isinstance(w, CheckboxInput):
        css = "h-4 w-4 rounded border-input accent-primary cursor-pointer mt-0.5"
    elif isinstance(w, Textarea):
        css = (
            "flex min-h-[80px] w-full rounded-md border border-input bg-transparent "
            "px-3 py-2 text-sm shadow-sm transition-colors resize-y "
            "placeholder:text-muted-foreground focus-visible:outline-none "
            "focus-visible:ring-1 focus-visible:ring-ring "
            "disabled:cursor-not-allowed disabled:opacity-50"
        ) + err
    elif isinstance(w, (Select, SelectMultiple)):
        css = base + " cursor-pointer" + err
    elif isinstance(w, FileInput):
        css = (
            "flex h-9 w-full rounded-md border border-input bg-transparent "
            "px-3 py-1 text-sm cursor-pointer "
            "file:border-0 file:bg-transparent file:text-sm "
            "file:font-medium file:text-foreground"
        ) + err
    else:
        css = base + err

    return mark_safe(bound_field.as_widget(attrs={"class": css}))

# ── Avatar filters ────────────────────────────────────────────────────────────

_AVATAR_COLORS = [
    "bg-blue-100 text-blue-700",
    "bg-violet-100 text-violet-700",
    "bg-green-100 text-green-700",
    "bg-pink-100 text-pink-700",
    "bg-amber-100 text-amber-700",
    "bg-teal-100 text-teal-700",
    "bg-rose-100 text-rose-700",
    "bg-indigo-100 text-indigo-700",
    "bg-orange-100 text-orange-700",
    "bg-cyan-100 text-cyan-700",
]


@register.filter
def initials(value, count=2):
    """Extract up to 2 initials from a name."""
    parts = str(value).strip().split()
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


@register.filter
def avatar_color(value):
    """Return a deterministic bg+text color pair for a name."""
    idx = abs(hash(str(value))) % len(_AVATAR_COLORS)
    return _AVATAR_COLORS[idx]


# ── Calendar ──────────────────────────────────────────────────────────────────

import calendar as _calendar
import datetime as _datetime

_CAL_MONTHS = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]
_CAL_WDAYS = ["L", "M", "X", "J", "V", "S", "D"]

# Niveles de intensidad: 1-2 → warning · 3-4 → destructive (ver input.css).
# Anclas para el scanner de Tailwind: cal-heat-0 cal-heat-1 cal-heat-2 cal-heat-3 cal-heat-4 cal-day cal-dot cal-day-off cal-today
_CAL_HEAT_LEVELS = 4


@register.simple_tag
def uikit_calendar_grid(days=None, year="", month="", max_value="", clickable_default="false"):
    """
    Construye la rejilla mensual para <c-calendar>.

    Args:
        days: dict {"YYYY-MM-DD": {"value": int, "label": str, "detail": str,
                                    "clickable": bool, "url": str}} (todo opcional)
        year / month: enteros o strings; vacío = mes en curso.
        max_value: valor al que satura la escala de color; vacío = max de los datos (mín. 1).
        clickable_default: "true"/"false" — si los días sin flag 'clickable' son cliqueables.

    Returns dict: {year, month, month_name, wdays, weeks}
        weeks = lista de semanas; cada semana, 7 celdas:
        {date, iso, day, in_month, today, value, label, detail, clickable, url, heat}
    """
    today = _datetime.date.today()
    y = int(year) if str(year).strip() else today.year
    m = int(month) if str(month).strip() else today.month
    days = days or {}
    default_clickable = str(clickable_default).lower() == "true"

    # Escala: valor de saturación
    values = [d.get("value", 0) or 0 for d in days.values() if isinstance(d, dict)]
    if str(max_value).strip():
        saturation = max(int(max_value), 1)
    else:
        saturation = max(values) if values else 1
        saturation = max(saturation, 1)

    weeks = []
    for week in _calendar.Calendar(firstweekday=0).monthdatescalendar(y, m):
        row = []
        for date in week:
            iso = date.isoformat()
            info = days.get(iso) or {}
            value = info.get("value", 0) or 0
            heat = 0
            if value > 0:
                # 1..N → nivel 1.._CAL_HEAT_LEVELS proporcional a la saturación
                heat = min(_CAL_HEAT_LEVELS, max(1, round(value / saturation * _CAL_HEAT_LEVELS)))
            clickable = info.get("clickable", default_clickable)
            row.append({
                "date": date,
                "iso": iso,
                "day": date.day,
                "in_month": date.month == m,
                "today": date == today,
                "value": value,
                "label": info.get("label", ""),
                "detail": info.get("detail", ""),
                "clickable": bool(clickable),
                "url": info.get("url", ""),
                "heat": heat,
            })
        weeks.append(row)

    # Mes anterior / siguiente (para las flechas de navegación)
    prev_y, prev_m = (y - 1, 12) if m == 1 else (y, m - 1)
    next_y, next_m = (y + 1, 1) if m == 12 else (y, m + 1)

    return {
        "year": y,
        "month": m,
        "month_name": _CAL_MONTHS[m - 1],
        "wdays": _CAL_WDAYS,
        "weeks": weeks,
        "prev": {"year": prev_y, "month": prev_m},
        "next": {"year": next_y, "month": next_m},
    }
