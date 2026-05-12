"""
blog/models.py
--------------
Defines the database model for a blog Post.
Django will auto-create the table in SQLite via migrations.
"""

from django.db import models
from django.contrib.auth.models import User  # Built-in Django user model
from django.urls import reverse


class Post(models.Model):
    """
    Represents a single blog post.

    Fields:
        title       – Short headline shown on the list and detail pages
        content     – Full body text of the post
        author      – Foreign key to the Django User who created the post
        created_at  – Set automatically when the post is first saved
        updated_at  – Updated automatically every time the post is saved
    """

    title = models.CharField(max_length=200)
    content = models.TextField()

    # Link each post to the user who wrote it.
    # CASCADE means: if the user is deleted, their posts are deleted too.
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
    )

    # Auto-timestamps — Django handles these fields automatically
    created_at = models.DateTimeField(auto_now_add=True)  # Set once on creation
    updated_at = models.DateTimeField(auto_now=True)       # Updated on every save

    class Meta:
        # Show newest posts first everywhere by default
        ordering = ["-created_at"]

    def __str__(self):
        """Human-readable representation used in the admin and shell."""
        return self.title

    def get_absolute_url(self):
        """Return the URL for a single post's detail page."""
        return reverse("blog:post_detail", kwargs={"pk": self.pk})
