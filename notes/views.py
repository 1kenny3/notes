from django.shortcuts import render
from notes.forms import NoteSearchForm
from notes.models import Notes

# Create your views here.
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from django.urls import reverse, reverse_lazy


class NoteListView(ListView):
    model = Notes
    context_object_name = "note-list"
    template_name = "note_list.html"


class NoteCreateView(CreateView):
    model = Notes
    template_name = "create_note.html"
    fields = ["title", "text", "is_important"]
    success_url = reverse_lazy("note-list")


class DeleteNoteView(DeleteView):
    model = Notes
    context_object_name = "note"
    template_name = "delete_note.html"

    success_url = reverse_lazy("note-list")


class DetailNotesView(DetailView):
    model = Notes
    context_object_name = "note"
    template_name = "note_detail.html"


class UpdateNoteView(UpdateView):
    model = Notes
    context_object_name = "note"
    fields = ["title", "text", "is_important"]
    template_name = "update_note.html"
    success_url = reverse_lazy("note-list")


def search_notes(request):
    form = NoteSearchForm()
    results = None
    query = ""

    if request.method == "POST":
        form = NoteSearchForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data["query"]
            results = Notes.objects.filter(title__icontains=query)

    return render(
        request, "note_search.html", {"form": form, "results": results, "query": query}
    )
