from __future__ import annotations

import webloom_core.tags as core_tags
from webloom import (
    Abbr,
    Article,
    Aside,
    Audio,
    B,
    Blockquote,
    Br,
    Button,
    Canvas,
    Caption,
    Cite,
    Code,
    Col,
    Colgroup,
    Data,
    Datalist,
    Dd,
    DelTag,
    Details,
    Dfn,
    Dialog,
    Div,
    Dl,
    Dt,
    Em,
    Fieldset,
    Figcaption,
    Figure,
    Footer,
    Form,
    H3,
    H4,
    Hr,
    I,
    Iframe,
    Img,
    Input,
    Ins,
    Kbd,
    Label,
    Legend,
    Li,
    Main,
    Mark,
    Meter,
    Nav,
    Ol,
    Option,
    Output,
    P,
    Picture,
    Pre,
    Progress,
    Q,
    Rp,
    Rt,
    Ruby,
    Samp,
    Search,
    Section,
    Select,
    Small,
    Source,
    Span,
    Strong,
    Sub,
    Summary,
    Sup,
    Table,
    Tbody,
    Td,
    Textarea,
    Tfoot,
    Th,
    Thead,
    Time,
    Tr,
    Ul,
    VarTag,
    comment,
    custom_tag,
    raw_html,
    tag,
)

from showcase.components import section_panel
from showcase.pages.base import build_showcase_page
from showcase.styles import DOCS_SHEET, token


def _supported_tags() -> list[str]:
    names: set[str] = set()
    for export_name in core_tags.__all__:
        value = getattr(core_tags, export_name, None)
        tag_name = getattr(value, "tag", None)
        if isinstance(tag_name, str):
            names.add(tag_name)
    return sorted(names)


def build_html_gallery_page(request: object):
    tags = _supported_tags()
    tag_pills = [Span(name, class_="tag-pill") for name in tags]

    sections = [
        section_panel(
            "Semantic layout tags",
            "Article, sectioning, and navigation tags are first-class classes.",
            Main(
                Article(
                    H3("Article title"),
                    P("Article body composed in Python classes."),
                    Footer(Small("Article footer metadata")),
                    style={"border": f"1px solid {token('border')}", "border-radius": "12px", "padding": "0.8rem"},
                ),
                Aside(
                    P("Aside block for contextual info."),
                    style={"color": token("text_muted")},
                ),
                Nav(
                    Ul(Li("Overview"), Li("Specs"), Li("Examples")),
                    aria={"label": "Sub navigation"},
                ),
                class_="support-grid",
            ),
            custom_tag(
                "status-banner",
                "Custom tags are supported too.",
                class_="tag-pill",
                data={"source": "custom_tag"},
            ),
        ),
        section_panel(
            "Text semantics",
            "Inline tags, quotes, ruby text, and utility tags.",
            P(
                Abbr("DSL", title="Domain Specific Language"),
                " ",
                Strong("strong"),
                ", ",
                Em("em"),
                ", ",
                Mark("mark"),
                ", ",
                Small("small"),
                ", ",
                DelTag("deleted"),
                " / ",
                Ins("inserted"),
                ".",
            ),
            P(
                "Keyboard: ",
                Kbd("Ctrl+S"),
                "  sample: ",
                Samp("OK"),
                "  variable: ",
                VarTag("spacing_unit"),
                "  data tag: ",
                Data("42", value="42"),
            ),
            P(
                Q("Quoted text"),
                " and ruby example ",
                Ruby("Web", Rt("web"), Rp("("), Rt("loom"), Rp(")")),
            ),
            P(B("Bold"), " ", I("italic"), " ", Code("inline_code()"), Br(), Span("line after br")),
            Blockquote("Composable class-based UI reads well in Python."),
            Cite("showcase/pages/html_gallery.py"),
            P("Math: H", Sub("2"), "O and E=mc", Sup("2")),
            P(Dfn("Definition"), " tag sample."),
        ),
        section_panel(
            "Lists and table",
            "Ordered/unordered/definition lists plus full table markup.",
            Div(
                Ul(Li("Alpha"), Li("Beta"), Li("Gamma")),
                Ol(Li("Step one"), Li("Step two"), Li("Step three")),
                Dl(Dt("Render"), Dd("Generate HTML string"), Dt("Compose"), Dd("Build from classes")),
                class_="support-grid",
            ),
            Table(
                Caption("Feature support"),
                Colgroup(Col(span="1"), Col(span="1"), Col(span="1")),
                Thead(Tr(Th("Feature"), Th("API"), Th("Status"))),
                Tbody(
                    Tr(Td("Tags"), Td("webloom.tags"), Td("ready")),
                    Tr(Td("Styles"), Td("Style/StyleSheet"), Td("ready")),
                    Tr(Td("Django"), Td("webloom.django"), Td("optional")),
                ),
                Tfoot(Tr(Td("Total"), Td("3"), Td("green"))),
                style={"width": "100%", "border-collapse": "collapse"},
            ),
        ),
        section_panel(
            "Forms and interactive tags",
            "Inputs, datalist, select, meter/progress/output, details, and dialog.",
            Form(
                Fieldset(
                    Legend("Quick form"),
                    Label("Name", for_="name_input"),
                    Input(id="name_input", placeholder="Type here"),
                    Label("Plan", for_="plan_input"),
                    Input(id="plan_input", list="plans", placeholder="Choose plan"),
                    Datalist(
                        Option(value="Starter"),
                        Option(value="Pro"),
                        Option(value="Enterprise"),
                        id="plans",
                    ),
                    Label("Type"),
                    Select(Option("Internal"), Option("Public"), Option("Private")),
                    Label("Notes"),
                    Textarea("Write your notes", rows="3"),
                    Button("Submit", type="button"),
                ),
                style={"display": "grid", "gap": "0.5rem"},
            ),
            P("Progress ", Progress(value="72", max="100"), " Meter ", Meter(value="0.6", min="0", max="1")),
            P("Output: ", Output("done")),
            Details(Summary("Open details"), P("This section uses <details> and <summary>.")),
            Dialog(P("Dialog tag sample"), open=True),
            Search(Input(type="search", placeholder="Search sample")),
        ),
        section_panel(
            "Media and embedding tags",
            "Figure/picture/img plus audio/video/iframe/canvas placeholders.",
            Figure(
                Picture(
                    Source(srcset="https://picsum.photos/400/220.webp", type="image/webp"),
                    Img(src="https://picsum.photos/400/220", alt="Placeholder"),
                ),
                Figcaption("Figure + picture + source + img"),
            ),
            Audio(Source(src="about:blank", type="audio/mpeg"), controls=True),
            tag("video", Source(src="about:blank", type="video/mp4"), controls=True, width="280"),
            Canvas("Canvas placeholder", width="300", height="80"),
            Iframe(src="about:blank", title="Iframe sample", width="300", height="100"),
            Hr(),
            raw_html("<p style=\"margin:0;color:var(--text-muted)\">Raw HTML helper also works.</p>"),
            comment("Rendered with raw_html/comment helpers"),
        ),
        section_panel(
            "All supported tag names",
            "The list below is auto-generated from webloom_core.tags exports.",
            Div(*tag_pills, class_="tag-cloud"),
            P(f"Total discovered tags: {len(tags)}", style={"color": token("text_muted"), "margin-bottom": "0"}),
        ),
    ]

    return build_showcase_page(
        title="Webloom HTML Gallery",
        subtitle="Comprehensive HTML tag demo generated from Python classes.",
        active_path=getattr(request, "path", "/html/"),
        sections=sections,
        stylesheets=[DOCS_SHEET],
    )
