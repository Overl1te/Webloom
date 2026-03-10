from __future__ import annotations

from webloom import ResponsiveStyle, Style

from .theme import token

FEATURE_CARD_RESPONSIVE = ResponsiveStyle(
    base=Style(
        background=token("surface"),
        border=f"1px solid {token('border')}",
        border_radius=token("radius"),
        box_shadow=token("shadow"),
        padding="1rem",
        display="flex",
        flex_direction="column",
        gap="0.8rem",
        transition="transform 180ms ease, border-color 180ms ease, background 180ms ease",
    ),
    breakpoints={
        "md": Style(padding="1.2rem"),
        "lg": Style(padding="1.4rem"),
    },
    pseudos={
        "hover": Style(transform="translateY(-4px)", border_color=token("brand")),
        "focus_within": Style(border_color=token("accent")),
    },
    breakpoint_pseudos={
        "lg": {
            "hover": Style(transform="translateY(-6px) scale(1.01)"),
        }
    },
    media={
        "(prefers-reduced-motion: reduce)": Style(transition="none", transform="none"),
    },
    supports={
        "backdrop-filter: blur(6px)": Style(backdrop_filter="blur(6px)"),
    },
    support_pseudos={
        "backdrop-filter: blur(6px)": {
            "hover": Style(backdrop_filter="blur(10px)"),
        }
    },
)

BUTTON_RESPONSIVE = ResponsiveStyle(
    base=Style(
        border="1px solid transparent",
        border_radius="999px",
        padding="0.62rem 1rem",
        font_weight="600",
        text_decoration="none",
        display="inline-flex",
        align_items="center",
        justify_content="center",
        gap="0.4rem",
        transition="transform 140ms ease, background 140ms ease, color 140ms ease",
    ),
    pseudos={
        "hover": Style(transform="translateY(-1px)"),
        "active": Style(transform="translateY(0)"),
    },
    media={
        "(pointer: coarse)": Style(padding="0.78rem 1.1rem"),
    },
)

SECTION_RESPONSIVE = ResponsiveStyle(
    base=Style(
        border=f"1px solid {token('border')}",
        border_radius=token("radius"),
        background=token("surface"),
        padding="1rem",
    ),
    breakpoints={
        "md": Style(padding="1.2rem"),
        "lg": Style(padding="1.5rem"),
    },
)
