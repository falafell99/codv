"""
blog/admin.py
-------------
Registers the Post model with the Django admin site
so we can manage posts at /admin/.
"""

from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Customise how Posts appear in the Django admin interface."""

    # Columns shown in the list view
    list_display = ("title", "author", "created_at", "updated_at")

    # Add a sidebar filter by author
    list_filter = ("author",)

    # Enable search across title and content fields
    search_fields = ("title", "content")

    # Pre-fill the author field with the currently logged-in admin user
    def save_model(self, request, obj, form, change):
        if not obj.pk:  # Only set author on creation (not on edit)
            obj.author = request.user
        super().save_model(request, obj, form, change)
