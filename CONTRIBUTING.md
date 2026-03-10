# Contributing

## Local Setup

```bash
pip install -r requirements.txt
pip install -r requirements-django.txt
```

## Run Demo

```bash
cd examples/django_demo
python manage.py runserver
```

## Architecture

Webloom is split into three packages:

- `webloom`: public API layer and convenience imports.
- `webloom_core`: core HTML DSL (`Element`, tags, `Style`, `Page`, rendering).
- `webloom_django`: optional Django bridge (`WebloomPageView`, template tags, shortcuts).

### Rendering flow

1. You compose a tree of class-based elements (`Div`, `H1`, `Section`, etc.).
2. `Style` objects are converted to inline CSS (`snake_case -> kebab-case`).
3. `Page` wraps content into a full HTML document with defaults (`doctype`, `meta`, `title`).
4. Renderer outputs readable HTML (pretty mode by default).

### Django integration flow

1. `WebloomPageView.get_page()` returns a `Page` or renderable node.
2. `webloom_django.views.render_to_html()` resolves `.render()` or `str()`.
3. Response is returned as `text/html; charset=utf-8`.

## Repository Layout

```text
webloom/
  webloom/                      # public import surface
  webloom_core/                 # core DSL and renderer
  webloom_django/               # optional Django adapter
  examples/django_demo/         # runnable demo app
```

## Quality Checks

```bash
python -m build
python -m twine check dist/webloom-*
cd examples/django_demo
python manage.py check
```

## Publishing

Use `.env` in repo root:

```env
PYPI_API_TOKEN=pypi-...
TEST_PYPI_API_TOKEN=pypi-...
```

Then:

```powershell
./publish.ps1 -TestPyPI
./publish.ps1
```

## Pull Request Checklist

- Keep API changes backward-compatible where possible.
- Update docs if behavior changes.
- Do not commit generated files (`dist/`, `*.egg-info`, `__pycache__`).