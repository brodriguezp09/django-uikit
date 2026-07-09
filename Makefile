.PHONY: css watch install icons build-pkg

## Install Tailwind deps (only needed once, or after pulling the repo)
install:
	cd tailwind && npm install

## Compile CSS once (minified) → src/uikit/static/uikit/css/uikit.css
css:
	cd tailwind && npm run build

## Watch for template changes and recompile on save
watch:
	cd tailwind && npm run watch

## Generate icon components from Lucide SVGs (requires npm install first)
icons:
	python tools/build_icons.py

## Build the pip package (wheel + sdist)
build-pkg:
	python -m build
