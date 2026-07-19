"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

from notes.views import (
    DeleteNoteView,
    DetailNotesView,
    NoteCreateView,
    NoteListView,
    UpdateNoteView,
    search_notes,
)

urlpatterns = [
    path("", NoteListView.as_view(), name="note-list"),
    path("create/", NoteCreateView.as_view(), name="create"),
    path("note/<int:pk>/delete/", DeleteNoteView.as_view(), name="delete-note"),
    path("note/<int:pk>/", DetailNotesView.as_view(), name="note-detail"),
    path("note/<int:pk>/edit/", UpdateNoteView.as_view(), name="update-note"),
    path("search/", search_notes, name="search-notes"),
]
