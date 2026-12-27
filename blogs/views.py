from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, GuestbookForm, NewPostForm, ProjectForm
from .models import BlogPost, GuestbookEntry, Project


def landing(request):
    return render(request, "blogs/landing.html")


def tart(request):
    return render(request, "blogs/tart.html")


def notes(request):
    posts = BlogPost.objects.select_related("owner").all()
    return render(request, "blogs/notes.html", {"posts": posts})


@login_required
def new_post(request):
    if not request.user.is_superuser:
        messages.error(request, "Only the site owner can publish posts.")
        return redirect("notes")

    if request.method == "POST":
        form = NewPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            messages.success(request, "Post published.")
            return redirect("notes")
    else:
        form = NewPostForm()

    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "mode": "new"},
    )


@login_required
def edit_post(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)

    # Only the site owner (superuser) can edit posts.
    if not request.user.is_superuser:
        messages.error(
            request,
            "Only the site owner can edit posts.",
        )
        return redirect("notes")

    if request.method == "POST":
        form = EditPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated.")
            return redirect("notes")
    else:
        form = EditPostForm(instance=post)

    return render(
        request,
        "blogs/post_form.html",
        {"form": form, "mode": "edit", "post": post},
    )


# ---------- Projects ----------

def projects(request):
    items = Project.objects.select_related("owner").all()
    return render(request, "blogs/projects.html", {"projects": items})


@login_required
def new_project(request):
    if not request.user.is_superuser:
        messages.error(request, "Only the site owner can add projects.")
        return redirect("projects")

    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, "Project added.")
            return redirect("projects")
    else:
        form = ProjectForm()

    return render(
        request,
        "blogs/project_form.html",
        {"form": form, "mode": "new"},
    )


@login_required
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if not request.user.is_superuser:
        messages.error(request, "Only the site owner can edit projects.")
        return redirect("projects")

    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, "Project updated.")
            return redirect("projects")
    else:
        form = ProjectForm(instance=project)

    return render(
        request,
        "blogs/project_form.html",
        {"form": form, "mode": "edit", "project": project},
    )


@login_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if not request.user.is_superuser:
        messages.error(request, "Only the site owner can delete projects.")
        return redirect("projects")

    if request.method == "POST":
        project.delete()
        messages.success(request, "Project deleted.")
    return redirect("projects")


# ---------- Guestbook ----------

def guestbook(request):
    entries = GuestbookEntry.objects.select_related("author").all()
    form = GuestbookForm() if request.user.is_authenticated else None
    return render(
        request,
        "blogs/guestbook.html",
        {"entries": entries, "form": form},
    )


@login_required
def add_message(request):
    if request.method == "POST":
        form = GuestbookForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.author = request.user
            entry.save()
            messages.success(request, "Thanks for your note.")
        else:
            messages.error(request, "Your note cannot be empty.")
    return redirect("guestbook")


@login_required
def delete_message(request, pk):
    entry = get_object_or_404(GuestbookEntry, pk=pk)

    if entry.author != request.user and not request.user.is_superuser:
        messages.error(request, "You can only delete your own notes.")
        return redirect("guestbook")

    if request.method == "POST":
        entry.delete()
        messages.success(request, "Note deleted.")
    return redirect("guestbook")