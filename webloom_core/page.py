from __future__ import annotations

from typing import Iterable

from .element import Element
from .style import Style
from .tags import Body, Head, Html, Meta, Title


class Page:
    """HTML document wrapper with sensible defaults."""

    def __init__(
        self,
        title: str,
        *body_children: object,
        lang: str = "en",
        body_style: Style | dict[str, object] | None = None,
        head_elements: Iterable[Element] | None = None,
    ) -> None:
        self.title = title
        self.lang = lang
        self.body_children = body_children
        self.body_style = body_style
        self.head_elements = list(head_elements or [])

    def render(self, pretty: bool = True) -> str:
        head = Head(
            Meta(charset="utf-8"),
            Meta(name="viewport", content="width=device-width, initial-scale=1"),
            Title(self.title),
            self.head_elements,
        )
        body = Body(*self.body_children, style=self.body_style)
        html = Html(head, body, lang=self.lang)
        doctype = "<!doctype html>"
        document = html.render(pretty=pretty)
        return f"{doctype}\n{document}" if pretty else doctype + document
