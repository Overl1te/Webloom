# Webloom Examples

This folder contains a complete Django showcase project for Webloom.

## Run

```bash
pip install -r ../requirements-django.txt
pip install -e ..
python manage.py migrate
python manage.py runserver
```

## Demo Routes

- `/` home page (decorators + shared components)
- `/styling/` styling lab (responsive, media/container/supports, external CSS file)
- `/html/` HTML gallery (semantic/form/media tags + supported tags cloud)
- `/cookbook/` code snippets and integration patterns

## Notes

- External stylesheet demo is generated at runtime to:
  - `example/static/generated/showcase-styling.css`
- `example/manage.py` adds the repository root to `sys.path`, so local source imports work without publishing first.
