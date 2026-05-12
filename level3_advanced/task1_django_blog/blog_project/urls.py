"""
blog_project/urls.py
---------------------
Root URL configuration.
Includes the blog app URLs and Django's built-in auth URLs
(login, logout, password change, etc.)
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin site at /admin/
    path("admin/", admin.site.urls),

    # Django's built-in auth views: login, logout, password_change, etc.
    # These use templates in registration/ — we provide login.html below.
    path("accounts/", include("django.contrib.auth.urls")),

    # Mount the blog app at the site root ("/")
    path("", include("blog.urls")),
]
