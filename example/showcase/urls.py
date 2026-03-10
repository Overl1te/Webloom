from django.urls import path

from .views import HomePageView, StylingLabView, cookbook_view, html_gallery_view

app_name = "showcase"

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("styling/", StylingLabView.as_view(), name="styling"),
    path("html/", html_gallery_view, name="html_gallery"),
    path("cookbook/", cookbook_view, name="cookbook"),
]
