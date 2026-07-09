/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "../src/uikit/templates/**/*.html",
    "../src/uikit/templatetags/*.py",
    "../src/uikit/static/uikit/js/uikit.js",
  ],

  safelist: [
    'w-[540px]', 'w-[720px]',
    'h-[450px]', 'h-[600px]',
  ],
  darkMode: "class",

  theme: {
    extend: {
      colors: {
        background:    "hsl(var(--background) / <alpha-value>)",
        foreground:    "hsl(var(--foreground) / <alpha-value>)",

        card: {
          DEFAULT:     "hsl(var(--card) / <alpha-value>)",
          foreground:  "hsl(var(--card-foreground) / <alpha-value>)",
        },
        popover: {
          DEFAULT:     "hsl(var(--popover) / <alpha-value>)",
          foreground:  "hsl(var(--popover-foreground) / <alpha-value>)",
        },
        primary: {
          DEFAULT:     "hsl(var(--primary) / <alpha-value>)",
          foreground:  "hsl(var(--primary-foreground) / <alpha-value>)",
        },
        secondary: {
          DEFAULT:     "hsl(var(--secondary) / <alpha-value>)",
          foreground:  "hsl(var(--secondary-foreground) / <alpha-value>)",
        },
        destructive: {
          DEFAULT:     "hsl(var(--destructive) / <alpha-value>)",
          foreground:  "hsl(var(--destructive-foreground) / <alpha-value>)",
        },
        muted: {
          DEFAULT:     "hsl(var(--muted) / <alpha-value>)",
          foreground:  "hsl(var(--muted-foreground) / <alpha-value>)",
        },
        accent: {
          DEFAULT:     "hsl(var(--accent) / <alpha-value>)",
          foreground:  "hsl(var(--accent-foreground) / <alpha-value>)",
        },
        border: "hsl(var(--border) / <alpha-value>)",
        input:  "hsl(var(--input) / <alpha-value>)",
        ring:   "hsl(var(--ring) / <alpha-value>)",
      },

      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },

      fontFamily: {
        sans: ["var(--font-sans)"],
        mono: ["var(--font-mono)"],
      },
    },
  },

  plugins: [],
};
