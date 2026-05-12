"""
blog/urls.py
------------
URL patterns for the blog app, mounted under the 'blog' namespace.
All patterns are included in blog_project/urls.py.
"""

from django.urls import path
from . import views

# Namespace lets us write {% url 'blog:post_list' %} in templates
app_name = "blog"

urlpatterns = [
    # Homepage — list all posts
    path("", views.PostListView.as_view(), name="post_list"),

    # Detail page — view a single post by its primary key
    path("post/<int:pk>/", views.PostDetailView.as_view(), name="post_detail"),

    # Create a new post
    path("post/new/", views.PostCreateView.as_view(), name="post_create"),

    # Edit an existing post
    path("post/<int:pk>/edit/", views.PostUpdateView.as_view(), name="post_update"),

    # Delete a post (shows confirmation page first)
    path("post/<int:pk>/delete/", views.PostDeleteView.as_view(), name="post_delete"),

    # Self-service user registration
    path("register/", views.RegisterView.as_view(), name="register"),
]
