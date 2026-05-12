"""
create_sample_data.py
---------------------
Run this once to create a superuser and some sample posts so you
can see the blog immediately without manually entering data.

Usage:
    python3 manage.py shell < create_sample_data.py

OR run it directly:
    python3 create_sample_data.py
"""

import os
import django

# Point Django at the project settings before importing any models
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "blog_project.settings")
django.setup()

from django.contrib.auth.models import User
from blog.models import Post

# ── Create a demo superuser if one doesn't already exist ──────────────────────
if not User.objects.filter(username="admin").exists():
    admin = User.objects.create_superuser(
        username="admin",
        email="admin@example.com",
        password="admin123",   # Change this in a real project!
    )
    print("✅ Superuser 'admin' created  (password: admin123)")
else:
    admin = User.objects.get(username="admin")
    print("ℹ️  Superuser 'admin' already exists — skipping creation.")

# ── Create sample blog posts ───────────────────────────────────────────────────
sample_posts = [
    {
        "title": "Welcome to Django Blog!",
        "content": (
            "This is the first post on our Django-powered blog.\n\n"
            "Django is a high-level Python web framework that encourages rapid "
            "development and clean, pragmatic design.\n\n"
            "Feel free to log in as 'admin' (password: admin123) and create your own posts!"
        ),
    },
    {
        "title": "How Django's ORM Works",
        "content": (
            "The Django ORM (Object-Relational Mapper) lets you interact with "
            "your database using Python objects instead of raw SQL.\n\n"
            "For example, to get all posts by a specific user:\n\n"
            "    Post.objects.filter(author__username='admin')\n\n"
            "Django translates this into a SQL SELECT query automatically."
        ),
    },
    {
        "title": "Class-Based Views vs Function-Based Views",
        "content": (
            "Django supports two styles of views:\n\n"
            "1. Function-Based Views (FBV) — simple functions that take a "
            "request and return a response.\n\n"
            "2. Class-Based Views (CBV) — reusable classes that provide "
            "common patterns like list, detail, create, update, delete.\n\n"
            "This blog uses CBVs (ListView, DetailView, CreateView, etc.) "
            "to keep the code concise and DRY."
        ),
    },
]

created_count = 0
for data in sample_posts:
    # Avoid creating duplicates if the script is run more than once
    if not Post.objects.filter(title=data["title"]).exists():
        Post.objects.create(author=admin, **data)
        created_count += 1

print(f"✅ Created {created_count} sample post(s).")
print("\nYou can now run the server:")
print("    python3 manage.py runserver")
print("Then visit: http://127.0.0.1:8000/")
print("Admin panel: http://127.0.0.1:8000/admin/")
