from __future__ import annotations

from typing import Any

from django.http import HttpRequest, HttpResponse

from webloom.django import WebloomPageView, render_page_response

from .pages import (
    build_cookbook_page,
    build_home_page,
    build_html_gallery_page,
    build_styling_page,
)


class HomePageView(WebloomPageView):
    pretty = True

    def get_page(self, request: HttpRequest, *args: Any, **kwargs: Any) -> object:
        return build_home_page(request)


class StylingLabView(WebloomPageView):
    pretty = True

    def get_page(self, request: HttpRequest, *args: Any, **kwargs: Any) -> object:
        return build_styling_page(request)


def html_gallery_view(request: HttpRequest) -> HttpResponse:
    return render_page_response(build_html_gallery_page(request), pretty=True)


def cookbook_view(request: HttpRequest) -> HttpResponse:
    return render_page_response(build_cookbook_page(request), pretty=True)
