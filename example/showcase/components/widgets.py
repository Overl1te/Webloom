from __future__ import annotations

from webloom import (
    A,
    B,
    Div,
    HeroPanel,
    P,
    Small,
    Span,
    Style,
    Ul,
    Li,
    component,
    custom_tag,
    raw_html,
    styled,
)

from showcase.styles import BUTTON_RESPONSIVE, FEATURE_CARD_RESPONSIVE, token


@styled(
    style=Style(
        border_color=token("border"),
        background=token("surface_soft"),
        color=token("text"),
    ),
    responsive=BUTTON_RESPONSIVE,
    class_="action-button",
)
@component
def action_button(label: str, href: str, variant: str = "ghost") -> A:
    variant_style = {
        "solid": Style(background=token("brand"), color="#06271f", border_color=token("brand")),
        "danger": Style(background=token("danger"), color="#fff", border_color=token("danger")),
        "ghost": Style(background=token("surface_soft"), color=token("text"), border_color=token("border")),
    }.get(variant, Style())

    return A(
        label,
        href=href,
        style=variant_style,
        data={"variant": variant},
        aria={"label": f"{label} ({variant})"},
    )


@component
def feature_card(title: str, description: str, href: str, tags: list[str]) -> Div:
    tag_nodes = [
        custom_tag(
            "status-chip",
            tag,
            class_="tag-pill",
            data={"tag": tag.lower().replace(" ", "-")},
        )
        for tag in tags
    ]

    return Div(
        Div(
            B(title, style=Style(font_size="1.08rem")),
            P(description, style=Style(margin="0.45rem 0 0", color=token("text_muted"))),
        ),
        Div(
            Div(*tag_nodes, class_="tag-cloud"),
            A("Open section ->", href=href, class_="nav-link"),
            class_="support-grid",
        ),
        class_="feature-card",
        responsive=FEATURE_CARD_RESPONSIVE,
        data={"component": "feature-card"},
    )


@component
def hero_block(title: str, message: str) -> HeroPanel:
    return HeroPanel(
        Div(
            Span("new", class_="tag-pill", style=Style(color="#06271f", background=token("brand"), border="none")),
            Span("  Python-first UI DSL", style=Style(color=token("text_muted"), margin_left="0.45rem")),
            style=Style(margin_bottom="0.8rem"),
        ),
        B(title, style=Style(font_size="1.25rem")),
        P(message, style=Style(color=token("text_muted"), margin_top="0.6rem")),
        raw_html("<p style=\"margin:0.55rem 0 0;color:var(--accent)\">No HTML templates required.</p>"),
        class_="feature-card lab-hero",
        responsive=FEATURE_CARD_RESPONSIVE,
        aria={"live": "polite"},
    )


@component
def kpi_strip(items: list[tuple[str, str]]) -> Div:
    return Div(
        Ul(
            *[
                Li(
                    Div(
                        Span(value, style=Style(font_weight="700", font_size="1.08rem")),
                        Small(label, style=Style(color=token("text_muted"), display="block")),
                        class_="feature-card lab-kpi",
                        responsive=FEATURE_CARD_RESPONSIVE,
                    )
                )
                for label, value in items
            ],
            class_="lab-grid",
            style=Style(list_style="none", margin="0", padding="0"),
        ),
        class_="lab-zone",
    )
