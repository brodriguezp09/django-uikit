# Tematización — Colores, tipografía y dark mode

La librería usa CSS custom properties (variables) para todos sus colores y estilos.
Para adaptar el look a la marca del proyecto basta con sobreescribir esas variables
en el CSS del proyecto — sin tocar ningún fichero de la librería.

---

## Variables disponibles

Todas las variables se definen en `:root` (modo claro) y `.dark` (modo oscuro).
Los valores son tripletas HSL sin la función `hsl()` — esto permite aplicar opacidad
desde Tailwind con la sintaxis `hsl(var(--primary) / 0.5)`.

```css
:root {
  /* Fondos */
  --background:   0 0% 100%;      /* fondo de la página */
  --foreground:   240 10% 3.9%;   /* texto principal */

  /* Tarjetas y popovers */
  --card:         0 0% 100%;
  --card-foreground: 240 10% 3.9%;
  --popover:      0 0% 100%;
  --popover-foreground: 240 10% 3.9%;

  /* Color principal (botones primarios, anillos de foco…) */
  --primary:            240 6% 18%;
  --primary-foreground: 0 0% 98%;

  /* Color secundario */
  --secondary:            240 4.8% 95.9%;
  --secondary-foreground: 240 5.9% 10%;

  /* Muted — textos y fondos apagados */
  --muted:            240 4.8% 95.9%;
  --muted-foreground: 240 3.8% 46.1%;

  /* Accent — hover de items de menú, tabs activos… */
  --accent:            240 4.8% 95.9%;
  --accent-foreground: 240 5.9% 10%;

  /* Destructivo — botones y alertas de error */
  --destructive:            0 72% 45%;
  --destructive-foreground: 0 0% 98%;

  /* Warning — niveles intermedios (calendario, avisos) */
  --warning: 38 92% 50%;

  /* Bordes e inputs */
  --border: 240 5.9% 90%;
  --input:  240 5.9% 90%;
  --ring:   240 6% 18%;   /* anillo de foco */

  /* Forma de los bordes */
  --radius: 0.5rem;   /* 0 = sin redondeo · 0.75rem = más redondeado */

  /* Tipografía */
  --font-sans: "Geist", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
  --font-mono: "Geist Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
```

---

## Cómo sobreescribir en el proyecto

Añade un bloque `:root` en el CSS del proyecto **después** del `<link>` de uikit:

```html
{% load static %}
<link rel="stylesheet" href="{% static 'uikit/css/uikit.css' %}">
<style>
  :root {
    --primary:            221 83% 53%;   /* azul */
    --primary-foreground: 0 0% 100%;
    --radius: 0.375rem;
  }
</style>
```

O en un fichero `static/css/theme.css` del proyecto:

```html
<link rel="stylesheet" href="{% static 'uikit/css/uikit.css' %}">
<link rel="stylesheet" href="{% static 'css/theme.css' %}">
```

---

## Paletas de ejemplo

### Azul (estilo SaaS corporativo)
```css
:root {
  --primary:            221 83% 53%;
  --primary-foreground: 0 0% 100%;
  --ring:               221 83% 53%;
}
```

### Verde (salud, finanzas sostenibles)
```css
:root {
  --primary:            142 71% 35%;
  --primary-foreground: 0 0% 100%;
  --ring:               142 71% 35%;
}
```

### Violeta (herramientas creativas)
```css
:root {
  --primary:            263 70% 50%;
  --primary-foreground: 0 0% 100%;
  --ring:               263 70% 50%;
}
```

### Naranja cálido (e-commerce, hostelería)
```css
:root {
  --primary:            24 95% 50%;
  --primary-foreground: 0 0% 100%;
  --ring:               24 95% 50%;
}
```

### Sin redondeo (estilo más serio/institucional)
```css
:root {
  --radius: 0rem;
}
```

### Muy redondeado (estilo amigable/consumer)
```css
:root {
  --radius: 1rem;
}
```

---

## Dark mode

La librería incluye estilos para modo oscuro aplicados cuando el elemento `html`
o `body` tiene la clase `dark`.

### Activar dark mode fijo
```html
<html lang="es" class="dark">
```

### Toggle con Alpine.js (guardado en localStorage)

```html
<html lang="es" x-data x-bind:class="$store.theme.dark ? 'dark' : ''" x-cloak>
<head>
  ...
  <script>
    // Leer preferencia antes de que Alpine arranque (evita flash)
    if (localStorage.theme === 'dark' ||
       (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
      document.documentElement.classList.add('dark')
    }
  </script>
</head>
<body>
  <!-- Botón toggle -->
  <button @click="$store.theme.toggle()" class="...">
    <c-icon.sun  class="w-4 h-4" x-show="$store.theme.dark" />
    <c-icon.moon class="w-4 h-4" x-show="!$store.theme.dark" />
  </button>
</body>
</html>
```

```html
<!-- Al final del body, antes de cerrar </body> -->
<script>
  document.addEventListener('alpine:init', () => {
    Alpine.store('theme', {
      dark: localStorage.theme === 'dark' ||
            (!('theme' in localStorage) && window.matchMedia('(prefers-color-scheme: dark)').matches),
      toggle() {
        this.dark = !this.dark
        localStorage.theme = this.dark ? 'dark' : 'light'
        document.documentElement.classList.toggle('dark', this.dark)
      }
    })
  })
</script>
```

### Variables del modo oscuro (referencia)

```css
.dark {
  --background:   240 10% 3.9%;
  --foreground:   0 0% 98%;
  --card:         240 6% 6%;
  --card-foreground: 0 0% 98%;
  --popover:      240 6% 7%;
  --popover-foreground: 0 0% 98%;
  --primary:            240 5% 78%;
  --primary-foreground: 240 6% 10%;
  --secondary:          240 4% 14%;
  --secondary-foreground: 0 0% 98%;
  --muted:              240 4% 14%;
  --muted-foreground:   240 5% 64.9%;
  --accent:             240 4% 14%;
  --accent-foreground:  0 0% 98%;
  --destructive:        0 70% 55%;
  --destructive-foreground: 0 0% 98%;
  --warning: 43 96% 56%;
  --border: 240 4% 16%;
  --input:  240 4% 16%;
  --ring:   240 5% 78%;
}
```

Para personalizar el modo oscuro de un proyecto añade un bloque `.dark` en el CSS
del proyecto después del de la librería:

```css
.dark {
  --primary:            221 83% 65%;   /* azul más claro en dark */
  --primary-foreground: 0 0% 5%;
}
```

---

## Tipografía personalizada

Para usar una fuente distinta a Geist, cárgala y sobreescribe la variable:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
  }
</style>
```

O con una fuente local (sin CDN):

```css
@font-face {
  font-family: "MiFuente";
  src: url("/static/fonts/MiFuente.woff2") format("woff2");
  font-display: swap;
}

:root {
  --font-sans: "MiFuente", ui-sans-serif, sans-serif;
}
```
