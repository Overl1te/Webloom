from webloom import A, Div, H1, H2, Header, Main, P, Page, Section

from . import styles


def build_about_page() -> Page:
    return Page(
        "Webloom About",
        Header(
            H1("About this project", style=styles.HEADER_TITLE),
            Div(
                A("Home", href="/", style=styles.NAV_LINK),
                A("About", href="/about/", style=styles.NAV_LINK),
            ),
            style=styles.HEADER,
        ),
        Main(
            Section(
                H2("Architecture"),
                P(
                    "webloom handles page DSL and rendering, while webloom_django provides Django integration.",
                    style=styles.MUTED,
                ),
                style=styles.CARD,
            ),
            style=styles.CONTAINER,
        ),
        lang="en",
        body_style=styles.PAGE,
    )