from webloom import A, Div, H1, H2, Header, Li, Main, P, Page, Section, Ul

from . import styles


def build_homepage() -> Page:
    return Page(
        "Webloom Home",
        Header(
            H1("Webloom", style=styles.HEADER_TITLE),
            Div(
                A("Home", href="/", style=styles.NAV_LINK),
                A("About", href="/about/", style=styles.NAV_LINK),
            ),
            style=styles.HEADER,
        ),
        Main(
            Section(
                H2("Build web pages with pure Python classes"),
                P(
                    "This page is generated at runtime without writing templates manually.",
                    style=styles.MUTED,
                ),
                Ul(
                    Li("Tag classes for markup"),
                    Li("Reusable style objects from styles.py"),
                    Li("Django view integration"),
                    style=styles.LIST,
                ),
                style=styles.CARD,
            ),
            style=styles.CONTAINER,
        ),
        lang="en",
        body_style=styles.PAGE,
    )