"""
blog/forms.py
-------------
Forms for the blog app:
  - PostForm     : create/edit blog posts
  - RegisterForm : new user self-registration (wraps UserCreationForm)
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Post


class PostForm(forms.ModelForm):
    """Form used on both the Create and Update views."""

    class Meta:
        model = Post
        # Author is set automatically in the view — the user should not pick it
        fields = ["title", "content"]

        # Add Bootstrap-friendly CSS classes and placeholders to the widgets
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter post title…",
            }),
            "content": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 10,
                "placeholder": "Write your post content here…",
            }),
        }


class RegisterForm(UserCreationForm):
    """
    Extends Django's built-in UserCreationForm to also collect an email address.
    UserCreationForm already handles:
      - username uniqueness check
      - password strength validation
      - password confirmation matching
    We just add an email field on top.
    """

    # Make email required (it is optional in the base User model)
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "your@email.com",
        }),
    )

    class Meta:
        model = User
        # Fields shown on the registration form
        fields = ["username", "email", "password1", "password2"]

    def save(self, commit=True):
        """Save the email address in addition to the default fields."""
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user
