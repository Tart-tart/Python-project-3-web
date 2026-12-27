from django.urls import path

from . import views

urlpatterns = [
    path("", views.landing, name="home"),
    path("tart/", views.tart, name="tart"),
    path("notes/", views.notes, name="notes"),
    path("new/", views.new_post, name="new_post"),
    path("<int:pk>/edit/", views.edit_post, name="edit_post"),
    path("projects/", views.projects, name="projects"),
    path("projects/new/", views.new_project, name="new_project"),
    path("projects/<int:pk>/edit/", views.edit_project, name="edit_project"),
    path("projects/<int:pk>/delete/", views.delete_project, name="delete_project"),
    path("guestbook/", views.guestbook, name="guestbook"),
    path("guestbook/add/", views.add_message, name="add_message"),
    path("guestbook/<int:pk>/delete/", views.delete_message, name="delete_message"),
]