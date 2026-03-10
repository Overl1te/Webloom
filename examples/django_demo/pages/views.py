from __future__ import annotations

from typing import Any

from django.http import HttpRequest

from webloom.django import WebloomPageView

from .index import build_about_page, build_homepage


class HomePageView(WebloomPageView):
    def get_page(self, request: HttpRequest, *args: Any, **kwargs: Any):
        return build_homepage()


class AboutPageView(WebloomPageView):
    def get_page(self, request: HttpRequest, *args: Any, **kwargs: Any):
        return build_about_page()