from __future__ import annotations

from html import escape
from typing import Any

from .style import Style

_VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


def _normalize_attr_name(key: str) -> str:
    if key == "class_":
        return "class"
    if key == "for_":
        return "for"
    return key.rstrip("_").replace("_", "-")


class Element:
    """Base HTML element class for Python-first page composition."""

    tag = "div"

    def __init__(self, *children: Any, style: Style | dict[str, object] | None = None, **attrs: Any) -> None:
        style_from_attrs = attrs.pop("style", None)
        self.style = Style.combine(style_from_attrs, style)

        self.attrs: dict[str, Any] = {}
        for key, value in attrs.items():
            if value is None or value is False:
                continue
            self.attrs[_normalize_attr_name(key)] = value

        self.children: list[Any] = []
        for child in children:
            self._append_child(child)

    def _append_child(self, child: Any) -> None:
        if child is None:
            return
        if isinstance(child, (list, tuple)):
            for nested in child:
                self._append_child(nested)
            return
        self.children.append(child)

    def _render_attrs(self) -> str:
        attrs = dict(self.attrs)
        if self.style:
            inline_style = self.style.to_inline()
            if inline_style:
                attrs["style"] = inline_style

        if not attrs:
            return ""

        rendered: list[str] = []
        for name, value in attrs.items():
            if value is True:
                rendered.append(name)
                continue
            rendered.append(f'{name}="{escape(str(value), quote=True)}"')
        return " " + " ".join(rendered)

    def _render_child(self, child: Any, pretty: bool, level: int) -> str:
        if isinstance(child, Element):
            return child.render(pretty=pretty, level=level)
        return ("  " * level if pretty else "") + escape(str(child))

    def render(self, pretty: bool = True, level: int = 0) -> str:
        indent = "  " * level if pretty else ""
        attrs = self._render_attrs()

        if self.tag in _VOID_TAGS:
            return f"{indent}<{self.tag}{attrs}>"

        if not self.children:
            return f"{indent}<{self.tag}{attrs}></{self.tag}>"

        text_only = all(not isinstance(child, Element) for child in self.children)
        if text_only:
            text = "".join(escape(str(child)) for child in self.children)
            return f"{indent}<{self.tag}{attrs}>{text}</{self.tag}>"

        if pretty:
            lines = [f"{indent}<{self.tag}{attrs}>"]
            for child in self.children:
                lines.append(self._render_child(child, pretty=True, level=level + 1))
            lines.append(f"{indent}</{self.tag}>")
            return "\n".join(lines)

        compact_children = "".join(self._render_child(child, pretty=False, level=0) for child in self.children)
        return f"<{self.tag}{attrs}>{compact_children}</{self.tag}>"

    def __str__(self) -> str:
        return self.render(pretty=False)
