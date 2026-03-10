from __future__ import annotations

from typing import Mapping


def _to_css_name(name: str) -> str:
    if name.startswith("--"):
        return name
    return name.strip("_").replace("_", "-")


class Style:
    """Simple style container that renders as inline CSS."""

    def __init__(self, **properties: object) -> None:
        self._values: dict[str, str] = {}
        for key, value in properties.items():
            self.set(key, value)

    def set(self, key: str, value: object) -> "Style":
        if value is None:
            return self
        self._values[_to_css_name(key)] = str(value)
        return self

    @classmethod
    def combine(cls, *items: "Style | Mapping[str, object] | None") -> "Style":
        merged = cls()
        for item in items:
            if item is None:
                continue
            if isinstance(item, Style):
                for key, value in item._values.items():
                    merged._values[key] = value
                continue
            for key, value in item.items():
                if value is None:
                    continue
                merged._values[_to_css_name(key)] = str(value)
        return merged

    def to_inline(self) -> str:
        return "; ".join(f"{key}: {value}" for key, value in self._values.items())

    def __bool__(self) -> bool:
        return bool(self._values)

    def __repr__(self) -> str:
        return f"Style({self._values!r})"
