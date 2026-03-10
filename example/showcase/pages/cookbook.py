from __future__ import annotations

from webloom import Div, Li, P, Strong, Style, Ul

from showcase.components import code_block, section_panel
from showcase.pages.base import build_showcase_page
from showcase.styles import DOCS_SHEET, token


def build_cookbook_page(request: object):
    quick_start = """from webloom import Div, H1, P, Page

page = Page(
    "My Page",
    Div(
        H1("Hello from Python"),
        P("No template files needed.")
    ),
)

html = page.render(pretty=True)
"""

    responsive_snippet = """from webloom import Div, ResponsiveStyle, Style

card_style = ResponsiveStyle(
    base=Style(padding="1rem", border_radius="14px"),
    breakpoints={"md": Style(padding="1.3rem")},
    pseudos={"hover": Style(transform="translateY(-4px)")},
    media={"(prefers-reduced-motion: reduce)": Style(transition="none")},
    supports={"display: grid": Style(display="grid", gap="0.75rem")},
)

card = Div("Adaptive card", responsive=card_style)
"""

    stylesheet_snippet = """from webloom import Style, StyleSheet, MediaQuery

sheet = StyleSheet()
sheet.add_rule(".btn", Style(padding="0.6rem 1rem", border_radius="999px"))
sheet.add_pseudo(".btn", "hover", Style(transform="translateY(-1px)"))
sheet.add_media(MediaQuery(min_width="960px"), ".grid", Style(grid_template_columns="1fr 1fr"))
sheet.add_keyframes("fade", {"0%": Style(opacity="0"), "100%": Style(opacity="1")})
"""

    django_snippet = """from webloom.django import WebloomPageView, render_page_response

class HomeView(WebloomPageView):
    def get_page(self, request, *args, **kwargs):
        return build_home_page(request)

def html_gallery_view(request):
    return render_page_response(build_html_gallery_page(request))
"""

    decorator_snippet = """@with_themes(APP_THEME)
@with_stylesheets(BASE_SHEET, DOCS_SHEET)
@page_component("Demo")
def build_demo_page(request):
    return page_shell("Demo", "Subtitle", request.path, section_panel(...))
"""

    sections = [
        section_panel(
            "What this demo covers",
            "Checklist of implemented Webloom capabilities in one Django app.",
            Ul(
                Li("Core page and element composition"),
                Li("Theme tokens via CSS variables"),
                Li("Reusable responsive styles + pseudo/media/supports"),
                Li("Global stylesheet API with at-rules"),
                Li("Selector DSL"),
                Li("Class-based and function-based Django integration"),
                style=Style(margin="0", padding_left="1.15rem"),
            ),
            P(
                Strong("Tip:"),
                " Use this page as copy-paste source while building your own app.",
                style=Style(color=token("text_muted"), margin_bottom="0"),
            ),
        ),
        section_panel(
            "Quick start snippets",
            "Minimal snippets for each major API area.",
            Div(
                code_block("page.py", quick_start),
                code_block("responsive.py", responsive_snippet),
                code_block("stylesheet.py", stylesheet_snippet),
                class_="cards-grid",
            ),
        ),
        section_panel(
            "Django + decorators snippets",
            "These are the same patterns used by this showcase app.",
            code_block("views.py", django_snippet),
            code_block("decorators.py", decorator_snippet),
        ),
    ]

    return build_showcase_page(
        title="Webloom Cookbook",
        subtitle="Reusable snippets and architecture patterns for production apps.",
        active_path=getattr(request, "path", "/cookbook/"),
        sections=sections,
        stylesheets=[DOCS_SHEET],
    )
