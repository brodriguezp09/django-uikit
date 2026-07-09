from django.shortcuts import render, redirect
from django.contrib import messages


def index(request):
    return redirect("demo-buttons")

def buttons(request):      return render(request, "demo/buttons.html")
def icons(request):        return render(request, "demo/icons.html")
def inputs(request):       return render(request, "demo/inputs.html")
def form_fields(request):  return render(request, "demo/form-fields.html")
def controls(request):     return render(request, "demo/controls.html")
def rich_textarea(request):return render(request, "demo/rich-textarea.html")
def card(request):         return render(request, "demo/card.html")
def accordion(request):    return render(request, "accordion.html")
def alert(request):        return render(request, "alert.html")
def toasts(request):       return render(request, "toasts.html")
def breadcrumb(request):   return render(request, "breadcrumb.html")

def toasts_add(request):
    if request.method == "POST":
        level = request.POST.get("level", "info")
        msg   = request.POST.get("msg", "Mensaje de prueba.")
        if level == "multi":
            messages.success(request, "¡Operación completada con éxito!")
            messages.warning(request, "Algunos elementos necesitan revisión.")
            messages.error(request, "No se pudo procesar el archivo adjunto.")
            messages.info(request, "Se enviará una confirmación por email.")
        elif level == "success":
            messages.success(request, msg)
        elif level == "error":
            messages.error(request, msg)
        elif level == "warning":
            messages.warning(request, msg)
        else:
            messages.info(request, msg)
    return redirect("demo-toasts")
def datepicker(request):   return render(request, "datepicker.html")
def dialog(request):       return render(request, "dialog.html")
def dropdown(request):     return render(request, "dropdown.html")
def input_group(request):  return render(request, "input-group.html")
def menubar(request):      return render(request, "menubar.html")
def nav_menu(request):     return render(request, "nav-menu.html")

def pagination(request):
    from django.core.paginator import Paginator
    # 120 fake items
    items = [{"id": i, "title": f"Artículo #{i}", "category": ["Tecnología","Diseño","Negocios","Cultura"][i%4]} for i in range(1, 121)]
    paginator = Paginator(items, 10)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)
    return render(request, "demo/pagination.html", {"page_obj": page_obj})

def separator(request):     return render(request, "demo/separator.html")

def sheet(request):         return render(request, "demo/sheet.html")

def sidebar(request):       return render(request, "demo/sidebar.html")

def table(request):
    from django.core.paginator import Paginator

    ALL_USERS = [
        {"id": 1,  "name": "Borja Rodríguez",  "email": "borja@acme.com",     "phone": "+34 612 345 678", "role": "Admin",  "plan": "Enterprise", "status": "Active",   "joined": "10 ene 2024", "last_login": "Hoy, 09:14",  "twofa": "Activado",    "location": "Madrid, ES",     "projects": 14, "tasks": 8,  "revenue": "€12.4k"},
        {"id": 2,  "name": "Ana García",        "email": "ana@acme.com",       "phone": "+34 623 456 789", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "14 feb 2024", "last_login": "Ayer, 18:30", "twofa": "Activado",    "location": "Barcelona, ES",  "projects": 7,  "tasks": 3,  "revenue": "€3.1k"},
        {"id": 3,  "name": "Carlos López",      "email": "carlos@globex.com",  "phone": "+34 634 567 890", "role": "Viewer", "plan": "Free",       "status": "Inactive", "joined": "5 mar 2024",  "last_login": "15 may 2024", "twofa": "Desactivado", "location": "Valencia, ES",   "projects": 2,  "tasks": 0,  "revenue": "€0"},
        {"id": 4,  "name": "María Sanz",        "email": "maria@initech.com",  "phone": "+34 645 678 901", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "22 mar 2024", "last_login": "Hoy, 11:02",  "twofa": "Activado",    "location": "Sevilla, ES",    "projects": 9,  "tasks": 12, "revenue": "€5.8k"},
        {"id": 5,  "name": "David Torres",      "email": "david@acme.com",     "phone": "+34 656 789 012", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "1 abr 2024",  "last_login": "Hace 3 días", "twofa": "Desactivado", "location": "Bilbao, ES",      "projects": 3,  "tasks": 1,  "revenue": "€0"},
        {"id": 6,  "name": "Laura Martínez",    "email": "laura@umbrella.com", "phone": "+34 667 890 123", "role": "Admin",  "plan": "Enterprise", "status": "Active",   "joined": "18 abr 2024", "last_login": "Hoy, 08:45",  "twofa": "Activado",    "location": "Zaragoza, ES",   "projects": 21, "tasks": 5,  "revenue": "€18.9k"},
        {"id": 7,  "name": "Pablo Jiménez",     "email": "pablo@stark.com",    "phone": "+34 678 901 234", "role": "Editor", "plan": "Pro",        "status": "Inactive", "joined": "3 may 2024",  "last_login": "2 jun 2024",  "twofa": "Activado",    "location": "Málaga, ES",     "projects": 5,  "tasks": 0,  "revenue": "€2.2k"},
        {"id": 8,  "name": "Sofía Romero",      "email": "sofia@globex.com",   "phone": "+34 689 012 345", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "20 may 2024", "last_login": "Ayer, 14:22", "twofa": "Desactivado", "location": "Murcia, ES",      "projects": 1,  "tasks": 2,  "revenue": "€0"},
        {"id": 9,  "name": "Andrés Fernández",  "email": "andres@acme.com",    "phone": "+34 690 123 456", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "7 jun 2024",  "last_login": "Hoy, 10:30",  "twofa": "Activado",    "location": "Palma, ES",      "projects": 11, "tasks": 7,  "revenue": "€6.7k"},
        {"id": 10, "name": "Elena Moreno",      "email": "elena@initech.com",  "phone": "+34 601 234 567", "role": "Viewer", "plan": "Free",       "status": "Inactive", "joined": "25 jun 2024", "last_login": "10 ago 2024", "twofa": "Desactivado", "location": "Alicante, ES",   "projects": 0,  "tasks": 0,  "revenue": "€0"},
        {"id": 11, "name": "Javier Navarro",    "email": "javier@acme.com",    "phone": "+34 612 345 999", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "10 jul 2024", "last_login": "Hoy, 07:55",  "twofa": "Activado",    "location": "Valladolid, ES", "projects": 8,  "tasks": 4,  "revenue": "€4.5k"},
        {"id": 12, "name": "Carmen Vidal",      "email": "carmen@globex.com",  "phone": "+34 623 456 111", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "28 jul 2024", "last_login": "Hace 2 días", "twofa": "Desactivado", "location": "Córdoba, ES",    "projects": 2,  "tasks": 1,  "revenue": "€0"},
        {"id": 13, "name": "Roberto Giménez",   "email": "roberto@stark.com",  "phone": "+34 634 567 222", "role": "Admin",  "plan": "Enterprise", "status": "Active",   "joined": "12 ago 2024", "last_login": "Hoy, 12:00",  "twofa": "Activado",    "location": "Granada, ES",    "projects": 18, "tasks": 9,  "revenue": "€15.3k"},
        {"id": 14, "name": "Isabel Castillo",   "email": "isabel@acme.com",    "phone": "+34 645 678 333", "role": "Editor", "plan": "Pro",        "status": "Inactive", "joined": "30 ago 2024", "last_login": "1 oct 2024",  "twofa": "Activado",    "location": "Oviedo, ES",     "projects": 4,  "tasks": 0,  "revenue": "€1.8k"},
        {"id": 15, "name": "Marcos Herrera",    "email": "marcos@umbrella.com","phone": "+34 656 789 444", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "15 sep 2024", "last_login": "Ayer, 20:11", "twofa": "Desactivado", "location": "Vigo, ES",       "projects": 3,  "tasks": 2,  "revenue": "€0"},
    ]

    q      = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    role   = request.GET.get("role", "")
    plan   = request.GET.get("plan", "")

    users = ALL_USERS
    if q:
        ql = q.lower()
        users = [u for u in users if ql in u["name"].lower() or ql in u["email"].lower()]
    if status:
        users = [u for u in users if u["status"] == status]
    if role:
        users = [u for u in users if u["role"] == role]
    if plan:
        users = [u for u in users if u["plan"] == plan]

    paginator = Paginator(users, 8)
    page_obj  = paginator.get_page(request.GET.get("page", 1))

    return render(request, "demo/table.html", {
        "page_obj":  page_obj,
        "all_users": ALL_USERS,
        "q": q, "status": status, "role": role, "plan": plan,
        "total": len(users),
    })


def table_expand(request):
    ALL_USERS = [
        {"id": 1,  "name": "Borja Rodríguez",  "email": "borja@acme.com",     "phone": "+34 612 345 678", "role": "Admin",  "plan": "Enterprise", "status": "Active",   "joined": "10 ene 2024", "last_login": "Hoy, 09:14",  "twofa": "Activado",    "location": "Madrid, ES",     "projects": 14, "tasks": 8,  "revenue": "€12.4k"},
        {"id": 2,  "name": "Ana García",        "email": "ana@acme.com",       "phone": "+34 623 456 789", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "14 feb 2024", "last_login": "Ayer, 18:30", "twofa": "Activado",    "location": "Barcelona, ES",  "projects": 7,  "tasks": 3,  "revenue": "€3.1k"},
        {"id": 3,  "name": "Carlos López",      "email": "carlos@globex.com",  "phone": "+34 634 567 890", "role": "Viewer", "plan": "Free",       "status": "Inactive", "joined": "5 mar 2024",  "last_login": "15 may 2024", "twofa": "Desactivado", "location": "Valencia, ES",   "projects": 2,  "tasks": 0,  "revenue": "€0"},
        {"id": 4,  "name": "María Sanz",        "email": "maria@initech.com",  "phone": "+34 645 678 901", "role": "Editor", "plan": "Pro",        "status": "Active",   "joined": "22 mar 2024", "last_login": "Hoy, 11:02",  "twofa": "Activado",    "location": "Sevilla, ES",    "projects": 9,  "tasks": 12, "revenue": "€5.8k"},
        {"id": 5,  "name": "David Torres",      "email": "david@acme.com",     "phone": "+34 656 789 012", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "1 abr 2024",  "last_login": "Hace 3 días", "twofa": "Desactivado", "location": "Bilbao, ES",      "projects": 3,  "tasks": 1,  "revenue": "€0"},
        {"id": 6,  "name": "Laura Martínez",    "email": "laura@umbrella.com", "phone": "+34 667 890 123", "role": "Admin",  "plan": "Enterprise", "status": "Active",   "joined": "18 abr 2024", "last_login": "Hoy, 08:45",  "twofa": "Activado",    "location": "Zaragoza, ES",   "projects": 21, "tasks": 5,  "revenue": "€18.9k"},
        {"id": 7,  "name": "Pablo Jiménez",     "email": "pablo@stark.com",    "phone": "+34 678 901 234", "role": "Editor", "plan": "Pro",        "status": "Inactive", "joined": "3 may 2024",  "last_login": "2 jun 2024",  "twofa": "Activado",    "location": "Málaga, ES",     "projects": 5,  "tasks": 0,  "revenue": "€2.2k"},
        {"id": 8,  "name": "Sofía Romero",      "email": "sofia@globex.com",   "phone": "+34 689 012 345", "role": "Viewer", "plan": "Free",       "status": "Active",   "joined": "20 may 2024", "last_login": "Ayer, 14:22", "twofa": "Desactivado", "location": "Murcia, ES",      "projects": 1,  "tasks": 2,  "revenue": "€0"},
    ]
    return render(request, "demo/table_expand.html", {"users": ALL_USERS})


def badge(request):
    items = [
        {"name": "API Rate Limit",     "label": "Active",      "variant": "success",     "meta": "Updated 2 min ago"},
        {"name": "Background Job",     "label": "Pending",     "variant": "warning",     "meta": "Queued since 14:30"},
        {"name": "Nightly Sync",       "label": "Blocked",     "variant": "destructive", "meta": "Last run: yesterday"},
        {"name": "Cache Invalidation", "label": "In review",   "variant": "sky",         "meta": "3 regions affected"},
        {"name": "Deployment v2.4",    "label": "Draft",       "variant": "secondary",   "meta": "Not published"},
        {"name": "User Segmentation",  "label": "Experiment",  "variant": "violet",      "meta": "A/B test running"},
        {"name": "Newsletter",         "label": "Featured",    "variant": "pink",        "meta": "3.2k subscribers"},
        {"name": "Data Export",        "label": "Scheduled",   "variant": "teal",        "meta": "Every Sunday 00:00"},
    ]
    return render(request, "demo/badge.html", {"items": items})


# ── Form views ────────────────────────────────────────────────────────────────

def form(request):
    from .forms import ContactForm
    success = False
    if request.method == "POST":
        contact = ContactForm(request.POST)
        if contact.is_valid():
            success = True
            contact = ContactForm()
    else:
        contact = ContactForm()
    return render(request, "demo/form.html", {"contact": contact, "success": success})


def form_steps(request):
    from .forms import RegistrationForm
    success = False
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            success = True
            form = RegistrationForm()
    else:
        form = RegistrationForm()
    return render(request, "demo/form_steps.html", {"form": form, "success": success})


def form_django(request):
    from .forms import ContactForm
    success = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            success = True
            form = ContactForm()
    else:
        form = ContactForm()
    return render(request, "demo/form_django.html", {"form": form, "success": success})


def tabs(request):
    return render(request, "demo/tabs.html", {
        "overview_stats": [("Projects", "14"), ("Open tasks", "38"), ("Revenue", "€24.1k")],
        "activity": [
            {"user": "Borja",  "action": "pushed 3 commits to main",        "time": "2 min ago"},
            {"user": "Ana",    "action": "opened pull request #47",          "time": "18 min ago"},
            {"user": "Carlos", "action": "closed issue #112",                "time": "1 hour ago"},
            {"user": "María",  "action": "deployed v2.4 to production",      "time": "3 hours ago"},
        ],
        "notifications": [
            {"label": "Email digest",      "desc": "Receive a daily summary of activity", "status": "On",  "variant": "success"},
            {"label": "Push notifications","desc": "Alerts on your mobile device",         "status": "Off", "variant": "secondary"},
            {"label": "Security alerts",   "desc": "Login attempts and access changes",    "status": "On",  "variant": "success"},
            {"label": "Marketing emails",  "desc": "Product news and feature updates",     "status": "Off", "variant": "secondary"},
        ],
    })


def avatar(request):
    return render(request, "demo/avatar.html", {
        "users_status": [
            {"name": "Borja Rodríguez", "status": "online"},
            {"name": "Ana García",      "status": "away"},
            {"name": "Carlos López",    "status": "busy"},
            {"name": "María Sanz",      "status": "offline"},
        ],
        "users_colors": [
            "Borja Rodríguez", "Ana García", "Carlos López", "María Sanz",
            "David Torres", "Laura Martínez", "Pablo Jiménez", "Sofía Romero",
            "Andrés Fernández", "Elena Moreno",
        ],
        "users_group": [
            {"name": "Borja Rodríguez", "src": "https://i.pravatar.cc/150?img=1"},
            {"name": "Ana García",      "src": "https://i.pravatar.cc/150?img=5"},
            {"name": "Carlos López",    "src": ""},
            {"name": "María Sanz",      "src": "https://i.pravatar.cc/150?img=9"},
            {"name": "David Torres",    "src": ""},
            {"name": "Laura Martínez",  "src": "https://i.pravatar.cc/150?img=16"},
            {"name": "Pablo Jiménez",   "src": ""},
        ],
        "users_list": [
            {"name": "Borja Rodríguez", "email": "borja@acme.com",     "role": "Admin",  "status": "online",  "badge_variant": "destructive"},
            {"name": "Ana García",      "email": "ana@acme.com",       "role": "Editor", "status": "online",  "badge_variant": "info"},
            {"name": "Carlos López",    "email": "carlos@globex.com",  "role": "Viewer", "status": "away",    "badge_variant": "secondary"},
            {"name": "María Sanz",      "email": "maria@initech.com",  "role": "Editor", "status": "offline", "badge_variant": "info"},
            {"name": "Laura Martínez",  "email": "laura@umbrella.com", "role": "Admin",  "status": "busy",    "badge_variant": "destructive"},
        ],
    })


def tooltip(request):
    toolbar = [{'label': 'Bold', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 4h8a4 4 0 0 1 4 4 4 4 0 0 1-4 4H6z"/><path d="M6 12h9a4 4 0 0 1 4 4 4 4 0 0 1-4 4H6z"/></svg>'}, {'label': 'Italic', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="4" x2="10" y2="4"/><line x1="14" y1="20" x2="5" y2="20"/><line x1="15" y1="4" x2="9" y2="20"/></svg>'}, {'label': 'Underline', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 4v6a6 6 0 0 0 12 0V4"/><line x1="4" y1="20" x2="20" y2="20"/></svg>'}, {'label': 'Align left', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="15" y2="12"/><line x1="3" y1="18" x2="18" y2="18"/></svg>'}, {'label': 'Link', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>'}, {'label': 'Image', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/></svg>'}, {'label': 'Undo', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 5.5 5.5v0a5.5 5.5 0 0 1-5.5 5.5H11"/></svg>'}, {'label': 'Redo', 'icon': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 14 5-5-5-5"/><path d="M20 9H9.5A5.5 5.5 0 0 0 4 14.5v0A5.5 5.5 0 0 0 9.5 20H13"/></svg>'}]
    return render(request, "demo/tooltip.html", {"toolbar": toolbar})


def skeleton(request):
    return render(request, "demo/skeleton.html", {
        "cards":         range(2),
        "rows":          range(5),
        "header_widths": ["w-full", "w-16", "w-20", "w-14", "w-12"],
        "text_lines":    ["w-full", "w-full", "w-4/5", "w-3/5"],
    })


def spinner(request):
    return render(request, "demo/spinner.html")

def spinner_htmx(request):
    import time
    time.sleep(1)
    from django.http import HttpResponse
    return HttpResponse('<span class="text-sm font-medium text-foreground">✓ Datos cargados correctamente</span>')


def switch(request):
    return render(request, "demo/switch.html")


def progress(request):
    return render(request, "demo/progress.html", {
        "upload_files": [
            {"name": "diseño-final.fig",    "size": "4.2 MB",  "value": 100},
            {"name": "video-presentacion.mp4","size": "128 MB", "value": 73},
            {"name": "assets.zip",           "size": "22 MB",  "value": 35},
            {"name": "backup-bd.sql",        "size": "8.9 MB", "value": 12},
        ],
    })


def combobox(request):
    import json
    frameworks = json.dumps([
        {"value": "django",  "label": "Django"},
        {"value": "rails",   "label": "Ruby on Rails"},
        {"value": "laravel", "label": "Laravel"},
        {"value": "flask",   "label": "Flask"},
        {"value": "fastapi", "label": "FastAPI"},
        {"value": "express", "label": "Express.js"},
        {"value": "nextjs",  "label": "Next.js"},
        {"value": "nuxt",    "label": "Nuxt.js"},
        {"value": "svelte",  "label": "SvelteKit"},
        {"value": "astro",   "label": "Astro"},
    ])
    countries = json.dumps([
        {"value": "es", "label": "España"},
        {"value": "mx", "label": "México"},
        {"value": "ar", "label": "Argentina"},
        {"value": "co", "label": "Colombia"},
        {"value": "cl", "label": "Chile"},
        {"value": "pe", "label": "Perú"},
        {"value": "us", "label": "Estados Unidos"},
        {"value": "gb", "label": "Reino Unido"},
        {"value": "de", "label": "Alemania"},
        {"value": "fr", "label": "Francia"},
        {"value": "it", "label": "Italia"},
        {"value": "pt", "label": "Portugal"},
    ])
    cities_list = [
        "Madrid","Barcelona","Valencia","Sevilla","Zaragoza","Málaga","Murcia",
        "Palma","Las Palmas","Bilbao","Alicante","Córdoba","Valladolid","Vigo",
        "Gijón","Hospitalet","A Coruña","Vitoria","Granada","Elche",
        "México DF","Guadalajara","Monterrey","Puebla","Tijuana",
        "Buenos Aires","Córdoba","Rosario","Mendoza","La Plata",
        "Bogotá","Medellín","Cali","Barranquilla","Cartagena",
        "Lima","Arequipa","Trujillo","Chiclayo","Iquitos",
        "Santiago","Valparaíso","Concepción","La Serena","Antofagasta",
    ]
    cities = json.dumps([{"value": c.lower().replace(" ", "-"), "label": c} for c in cities_list])
    return render(request, "demo/combobox.html", {
        "frameworks": frameworks,
        "countries":  countries,
        "cities":     cities,
    })


def tags_input(request):
    return render(request, "demo/tags_input.html")


def empty_state(request):
    return render(request, "demo/empty_state.html")


def popover(request):
    return render(request, "demo/popover.html", {
        "filter_states": [
            {"label": "Activo",    "checked": True},
            {"label": "Pendiente", "checked": True},
            {"label": "Archivado", "checked": False},
            {"label": "Borrador",  "checked": False},
        ],
        "colors": [
            {"name": "Slate",   "hex": "#64748b"},
            {"name": "Red",     "hex": "#ef4444"},
            {"name": "Orange",  "hex": "#f97316"},
            {"name": "Amber",   "hex": "#f59e0b"},
            {"name": "Yellow",  "hex": "#eab308"},
            {"name": "Lime",    "hex": "#84cc16"},
            {"name": "Green",   "hex": "#22c55e"},
            {"name": "Teal",    "hex": "#14b8a6"},
            {"name": "Cyan",    "hex": "#06b6d4"},
            {"name": "Sky",     "hex": "#0ea5e9"},
            {"name": "Blue",    "hex": "#3b82f6"},
            {"name": "Indigo",  "hex": "#6366f1"},
            {"name": "Violet",  "hex": "#8b5cf6"},
            {"name": "Purple",  "hex": "#a855f7"},
            {"name": "Pink",    "hex": "#ec4899"},
        ],
    })


def calendar_demo(request):
    """Demo del componente <c-calendar> con datos de ejemplo del mes pedido."""
    import datetime
    today = datetime.date.today()
    year = int(request.GET.get("year", today.year))
    month = int(request.GET.get("month", today.month))

    nombres = ["Ana G.", "Luis P.", "Marta R.", "Jorge M.", "Sara T."]
    dias = {}
    import calendar as cal
    for week in cal.Calendar().monthdatescalendar(year, month):
        for d in week:
            if d.month != month:
                continue
            if d.weekday() >= 5:  # fin de semana: sin clic
                dias[d.isoformat()] = {"clickable": False}
                continue
            n = (d.day * 7) % 6  # 0..5 determinista
            if n:
                dias[d.isoformat()] = {
                    "value": n,
                    "label": f"{n} asunto{'s' if n > 1 else ''} propio{'s' if n > 1 else ''}",
                    "detail": ", ".join(nombres[:n]),
                }
    return render(request, "calendar.html", {"dias": dias, "year": year, "month": month})
