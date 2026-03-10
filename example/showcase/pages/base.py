from __future__ import annotations

from typing import Iterable

from django.conf import settings

from webloom import Page, Style, StyleSheet

from showcase.components import page_shell
from showcase.styles import APP_THEME, BASE_SHEET, PRINT_SHEET


def build_showcase_page(
    *,
    title: str,
    subtitle: str,
    active_path: str,
    sections: Iterable[object],
    stylesheets: Iterable[StyleSheet | str] | None = None,
    use_external_css: bool = False,
    css_filename: str = "showcase.css",
) -> Page:
    all_stylesheets: list[StyleSheet | str] = [BASE_SHEET]
    if stylesheets:
        all_stylesheets.extend(stylesheets)
    all_stylesheets.append(PRINT_SHEET)

    page_kwargs: dict[str, object] = {"inline_css": not use_external_css}
    if use_external_css:
        static_url = settings.STATIC_URL if settings.STATIC_URL.endswith("/") else f"{settings.STATIC_URL}/"
        page_kwargs.update(
            {
                "css_output_path": settings.BASE_DIR / "static" / "generated" / css_filename,
                "css_href": f"{static_url}generated/{css_filename}",
                "inline_css": False,
            }
        )

    shell = page_shell(title, subtitle, active_path, *list(sections))
    return Page(
        title,
        shell,
        lang="en",
        body_style=Style(margin="0", min_height="100vh", background="var(--bg)", color="var(--text)"),
        themes=[APP_THEME],
        stylesheets=all_stylesheets,
        **page_kwargs,
    )
