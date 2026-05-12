# Django Blog — Level 3, Task 1

A fully functional blog web application built with **Django 4.2**.

## Features
- 📋 **List** all posts (paginated, 5 per page)
- 📄 **Read** a single post in full
- ✍️  **Create** new posts (login required)
- ✏️  **Edit** posts (author only)
- 🗑️  **Delete** posts with confirmation (author only)
- 🔐 **Login / Logout** using Django's built-in auth system
- 🛠️  **Admin panel** at `/admin/`

## Folder Structure
```
task1_django_blog/
├── blog/                   # Django app
│   ├── migrations/         # Database migrations (auto-generated)
│   ├── admin.py            # Admin site config
│   ├── forms.py            # PostForm (ModelForm)
│   ├── models.py           # Post model
│   ├── urls.py             # Blog URL patterns
│   └── views.py            # CRUD class-based views
├── blog_project/           # Project settings
│   ├── settings.py
│   ├── urls.py             # Root URL config
│   └── wsgi.py
├── templates/              # HTML templates
│   ├── base.html           # Shared layout (navbar, CSS)
│   ├── registration/
│   │   └── login.html      # Login page
│   └── blog/
│       ├── post_list.html
│       ├── post_detail.html
│       ├── post_form.html  # Shared create/edit form
│       └── post_confirm_delete.html
├── create_sample_data.py   # Seed script (run once)
├── db.sqlite3              # SQLite database (auto-created)
└── manage.py
```

## Quick Start

```bash
# 1. Install Django (already done if you followed the setup)
pip install django

# 2. Run migrations (already applied — run again if you change models)
python3 manage.py migrate

# 3. Seed sample data + create admin user
python3 create_sample_data.py
#   → admin / admin123

# 4. Start the development server
python3 manage.py runserver
```

Then open:
- **Blog**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/  (admin / admin123)
