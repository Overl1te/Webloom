from __future__ import annotations

from webloom import Theme

APP_THEME = Theme(
    bg="#090f1d",
    bg_alt="#0f1730",
    surface="#121b35",
    surface_soft="#1b2850",
    text="#ecf2ff",
    text_muted="#9fb0d8",
    brand="#44d4ad",
    brand_strong="#2cb893",
    accent="#f4ba64",
    border="rgba(255, 255, 255, 0.14)",
    danger="#ef6f77",
    radius="18px",
    page_max="1120px",
    shadow="0 14px 42px rgba(3, 7, 20, 0.5)",
    font_body="'Segoe UI', 'Helvetica Neue', Arial, sans-serif",
    font_mono="'Cascadia Code', Consolas, monospace",
)


def token(name: str, fallback: str | None = None) -> str:
    return APP_THEME.var(name, fallback)
