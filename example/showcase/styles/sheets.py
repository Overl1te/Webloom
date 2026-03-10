from __future__ import annotations

from webloom import ContainerQuery, MediaQuery, Style, StyleSheet, sel

from .theme import APP_THEME, token

BASE_SHEET = StyleSheet()
BASE_SHEET.add_theme(APP_THEME)
BASE_SHEET.add_font_face("WebloomDemoUI", "local('Segoe UI')")
BASE_SHEET.add_property(
    "ring-color",
    syntax='"<color>"',
    inherits=False,
    initial_value="#44d4ad",
)
BASE_SHEET.add_layer("reset")
BASE_SHEET.add_layer("base")
BASE_SHEET.add_layer("components")
BASE_SHEET.add_layer("utilities")
BASE_SHEET.add_layer_rule("reset", "*, *::before, *::after", Style(box_sizing="border-box"))
BASE_SHEET.add_layer_rule(
    "base",
    "html, body",
    Style(margin="0", padding="0", min_height="100%", background=token("bg"), color=token("text")),
)
BASE_SHEET.add_layer_rule(
    "base",
    "body",
    Style(font_family=token("font_body"), line_height="1.55"),
)
BASE_SHEET.add_layer_rule(
    "base",
    "a",
    Style(color=token("brand"), text_decoration="none"),
)
BASE_SHEET.add_layer_rule("base", "code, pre", Style(font_family=token("font_mono")))
BASE_SHEET.add_rule(
    ".content-shell",
    Style(
        width="100%",
        margin="0",
        padding="1.15rem clamp(0.8rem, 2vw, 1.8rem) 2rem",
    ),
)
BASE_SHEET.add_rule(
    ".top-nav",
    Style(
        position="sticky",
        top="0",
        z_index="15",
        background="linear-gradient(180deg, rgba(9, 15, 29, 0.95), rgba(9, 15, 29, 0.7))",
        backdrop_filter="blur(8px)",
        border_bottom=f"1px solid {token('border')}",
    ),
)
BASE_SHEET.add_rule(
    ".top-nav-inner",
    Style(
        width="100%",
        margin="0",
        padding="0.65rem clamp(0.8rem, 2vw, 1.8rem)",
        display="flex",
        flex_wrap="wrap",
        align_items="center",
        justify_content="space-between",
        gap="0.75rem",
    ),
)
BASE_SHEET.add_rule(
    ".nav-links",
    Style(
        margin="0",
        padding="0",
        list_style="none",
        display="flex",
        flex_wrap="wrap",
        gap="0.55rem",
    ),
)
_nav_link_selector = sel(".top-nav").descendant("a.nav-link")
BASE_SHEET.add_rule(
    _nav_link_selector,
    Style(
        padding="0.35rem 0.7rem",
        border_radius="999px",
        color=token("text"),
        border=f"1px solid {token('border')}",
        display="inline-flex",
        align_items="center",
        justify_content="center",
    ),
)
BASE_SHEET.add_pseudo(_nav_link_selector, "hover", Style(background=token("surface_soft"), color=token("brand")))
BASE_SHEET.add_rule(
    "a.nav-link[data-active=\"1\"]",
    Style(background=token("brand"), color="#05221b", border_color=token("brand")),
)
BASE_SHEET.add_rule(
    ".cards-grid",
    Style(display="grid", grid_template_columns="repeat(auto-fit, minmax(260px, 1fr))", gap="0.9rem"),
)
BASE_SHEET.add_media(
    custom="(prefers-reduced-motion: reduce)",
    selector="*",
    style=Style(animation="none !important", transition="none !important", scroll_behavior="auto !important"),
)
BASE_SHEET.add_rule(
    ".container-zone",
    Style(container_type="inline-size", container_name="cards"),
)
BASE_SHEET.add_container(
    ContainerQuery(name="cards", min_width="680px"),
    ".container-zone .feature-card",
    Style(display="grid", grid_template_columns="1.3fr 1fr", gap="0.9rem", align_items="start"),
)
BASE_SHEET.add_supports(
    "display: grid",
    ".support-grid",
    Style(display="grid", grid_template_columns="repeat(auto-fit, minmax(150px, 1fr))", gap="0.6rem"),
)
BASE_SHEET.add_keyframes(
    "rise-in",
    {
        "0%": Style(opacity="0", transform="translateY(14px)"),
        "100%": Style(opacity="1", transform="translateY(0)"),
    },
)
BASE_SHEET.add_scope(
    ".scoped-demo",
    ".scoped-title",
    Style(color=token("accent"), text_transform="uppercase", letter_spacing="0.08em"),
)
BASE_SHEET.add_rule(
    "main, section, article, aside, div, p, ul, ol, li, dl, dt, dd, form, fieldset, table, figure",
    Style(min_width="0"),
)
BASE_SHEET.add_rule(
    "img, video, iframe, canvas, audio, svg",
    Style(max_width="100%", height="auto"),
)
BASE_SHEET.add_rule("input, select, textarea, button", Style(max_width="100%"))
BASE_SHEET.add_rule(".section-panel form", Style(display="grid", gap="0.55rem", width="100%"))
BASE_SHEET.add_rule(".section-panel fieldset", Style(min_width="0", width="100%", margin="0"))
BASE_SHEET.add_rule(".section-panel form label", Style(display="block", margin_top="0.2rem"))
BASE_SHEET.add_rule(
    ".section-panel form input, .section-panel form select, .section-panel form textarea, .section-panel form button",
    Style(display="block", width="min(100%, 26rem)"),
)
BASE_SHEET.add_rule(
    "table",
    Style(width="100%", table_layout="fixed", border_collapse="collapse"),
)
BASE_SHEET.add_rule(
    "th, td",
    Style(
        text_align="left",
        padding="0.42rem",
        vertical_align="top",
        overflow_wrap="anywhere",
        border_bottom=f"1px solid {token('border')}",
    ),
)
BASE_SHEET.add_rule(
    ".section-panel, .feature-card, .code-snippet, .cards-grid > *, .support-grid > *",
    Style(min_width="0"),
)
BASE_SHEET.add_rule(".section-panel", Style(overflow="hidden"))
BASE_SHEET.add_rule(
    ".section-panel pre",
    Style(white_space="pre-wrap", overflow_wrap="anywhere", word_break="break-word"),
)
BASE_SHEET.extend(
    """
.app-shell {
  min-height: 100vh;
  background:
    radial-gradient(1000px 500px at 120% -10%, rgba(68, 212, 173, 0.18), transparent),
    radial-gradient(800px 450px at -20% -10%, rgba(244, 186, 100, 0.14), transparent),
    var(--bg);
}

.fade-in {
  animation: rise-in 360ms ease both;
}

body {
  overflow-x: hidden;
}
""".strip()
)

LAB_SHEET = StyleSheet()
LAB_SHEET.add_layer_rule(
    "components",
    ".lab-grid",
    Style(display="grid", gap="0.8rem", grid_template_columns="1fr"),
)
LAB_SHEET.add_media(MediaQuery(min_width="960px"), ".lab-grid", Style(grid_template_columns="1.05fr 1fr"))
LAB_SHEET.add_rule(
    ".lab-zone",
    Style(container_type="inline-size", container_name="lab-zone"),
)
LAB_SHEET.add_container(
    "lab-zone",
    ".lab-kpi",
    Style(font_size="1.05rem", padding="0.85rem"),
    min_width="520px",
)
LAB_SHEET.add_supports(
    "selector(:has(*))",
    rules=[
        ".lab-gallery:has(.feature-card:hover) .feature-card:not(:hover) { opacity: 0.68; }",
    ],
)
LAB_SHEET.add_raw(
    ".lab-hero { background: linear-gradient(135deg, rgba(68, 212, 173, 0.14), rgba(244, 186, 100, 0.12)); }"
)

DOCS_SHEET = StyleSheet()
DOCS_SHEET.add_rule(
    ".code-block",
    Style(
        border=f"1px solid {token('border')}",
        border_radius="12px",
        background="rgba(7, 12, 24, 0.76)",
        overflow_x="auto",
        font_size="0.91rem",
        min_width="0",
    ),
)
DOCS_SHEET.add_rule(
    ".code-block pre",
    Style(
        margin="0",
        padding="0.9rem 1rem",
        white_space="pre-wrap",
        overflow_wrap="anywhere",
        word_break="break-word",
    ),
)
DOCS_SHEET.add_rule(".tag-cloud", Style(display="flex", flex_wrap="wrap", gap="0.5rem"))
DOCS_SHEET.add_rule(
    ".tag-pill",
    Style(
        background=token("surface_soft"),
        border=f"1px solid {token('border')}",
        border_radius="999px",
        padding="0.22rem 0.62rem",
        font_size="0.82rem",
    ),
)

PRINT_SHEET = StyleSheet()
PRINT_SHEET.add_page(Style(size="A4", margin="14mm"))
PRINT_SHEET.add_media("print", "body", Style(background="#fff", color="#111"))
PRINT_SHEET.add_media("print", ".top-nav", Style(display="none"))
