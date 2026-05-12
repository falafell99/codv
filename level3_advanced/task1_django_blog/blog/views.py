"""
blog/views.py
-------------
All CRUD views for blog posts using Django's class-based generic views.

Views provided:
  PostListView   – Homepage: list all posts (newest first)
  PostDetailView – Read a single post
  PostCreateView – Write a new post  (login required)
  PostUpdateView – Edit an existing post (author only)
  PostDeleteView – Delete a post (author only)
  RegisterView   – Self-service user registration
"""

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import login          # Log the user in automatically after registration
from django.views.generic import (
    ListView, DetailView,
    CreateView, UpdateView, DeleteView,
)
from django.views import View                  # Base class for RegisterView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm, RegisterForm


# ── List ──────────────────────────────────────────────────────────────────────

class PostListView(ListView):
    """
    Shows all blog posts on the homepage, ordered newest → oldest.
    Template: blog/templates/blog/post_list.html
    Context variable: 'posts' (instead of the default 'object_list')
    """
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 5  # Show 5 posts per page — Django handles pagination for us


# ── Detail ────────────────────────────────────────────────────────────────────

class PostDetailView(DetailView):
    """
    Shows a single post with its full content.
    Template: blog/templates/blog/post_detail.html
    Context variable: 'post'
    """
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"


# ── Create ────────────────────────────────────────────────────────────────────

class PostCreateView(LoginRequiredMixin, CreateView):
    """
    Displays the PostForm and saves a new Post when submitted.
    LoginRequiredMixin redirects anonymous users to the login page.
    Template: blog/templates/blog/post_form.html
    """
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"

    def form_valid(self, form):
        """Set the author to the currently logged-in user before saving."""
        form.instance.author = self.request.user
        return super().form_valid(form)


# ── Update ────────────────────────────────────────────────────────────────────

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """
    Lets the post's author edit their post.
    UserPassesTestMixin calls test_func() to check permission;
    non-authors receive a 403 Forbidden response.
    Template: blog/templates/blog/post_form.html  (reused from Create)
    """
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"

    def test_func(self):
        """Allow access only if the logged-in user is the post's author."""
        post = self.get_object()
        return self.request.user == post.author


# ── Delete ────────────────────────────────────────────────────────────────────

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """
    Shows a confirmation page, then deletes the post on POST.
    After deletion, redirects to the homepage (post_list).
    Template: blog/templates/blog/post_confirm_delete.html
    """
    model = Post
    template_name = "blog/post_confirm_delete.html"
    context_object_name = "post"

    # reverse_lazy is used here instead of reverse() because the URL
    # is evaluated when the class is defined, not when a request arrives.
    success_url = reverse_lazy("blog:post_list")

    def test_func(self):
        """Only the post's author may delete it."""
        post = self.get_object()
        return self.request.user == post.author


# ── Register ──────────────────────────────────────────────────────────────────

class RegisterView(View):
    """
    Self-service user registration.
    GET  → show the empty RegisterForm
    POST → validate, save the new user, log them in, redirect to homepage.

    We use a plain View (not CreateView) so we can call login() right after
    the user is saved, giving them an instant session without a separate login step.
    """

    template_name = "registration/register.html"

    def get(self, request):
        """Show the registration form (already logged-in users go to homepage)."""
        if request.user.is_authenticated:
            return redirect("blog:post_list")
        form = RegisterForm()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        """Validate the form, create the user, and log them in automatically."""
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()              # Saves username, email, hashed password
            login(request, user)           # Create a session for the new user
            return redirect("blog:post_list")
        # Form has errors — re-render with validation messages
        return render(request, self.template_name, {"form": form})
