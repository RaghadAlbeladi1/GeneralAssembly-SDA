from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse
from .models import Note, Checklist, Pin
from .forms import ChecklistForm
from .models import Reaction
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


class Home(LoginView):
    template_name = 'home.html'


def about(request):
    return render(request, 'about.html')


@login_required
def note_index(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/index.html', {'notes': notes})


@login_required
def note_detail(request, note_id):
    note = Note.objects.get(id=note_id)
    form = ChecklistForm()
    reactions = Reaction.objects.all()
    is_pinned = hasattr(note, 'pin')

    if request.method == "POST":
        form = ChecklistForm(request.POST)
        if form.is_valid():
            new_task = form.save(commit=False)
            new_task.note = note
            new_task.save()
            return redirect('note-detail', note_id=note.id)

    return render(request, 'notes/detail.html', {
        "note": note,
        "form": form,
        "reactions": reactions,
        "is_pinned": is_pinned,
    })


class NoteCreate(LoginRequiredMixin, CreateView):
    model = Note
    fields = ['title', 'content', 'theme']

    def get_success_url(self):
        return reverse('note-detail', kwargs={'note_id': self.object.id})

    def form_valid(self, form):
        form.instance.user = self.request.user  
        return super().form_valid(form)


class NoteUpdate(LoginRequiredMixin, UpdateView):
    model = Note
    fields = ['title', 'content', 'theme']


class NoteDelete(LoginRequiredMixin, DeleteView):
    model = Note
    success_url = '/notes/'

@login_required
def toggle_task(request, item_id):
    task = get_object_or_404(Checklist, id=item_id)
    task.completed = not task.completed
    task.save()
    return redirect('note-detail', note_id=task.note.id)

@login_required
def delete_task(request, item_id):
    task = get_object_or_404(Checklist, id=item_id)
    note_id = task.note.id
    task.delete()
    return redirect('note-detail', note_id=note_id)


@login_required
def add_reaction(request, note_id, reaction_id):
    note = get_object_or_404(Note, id=note_id)
    reaction = get_object_or_404(Reaction, id=reaction_id)
    reaction.count += 1   
    reaction.save()
    note.reactions.add(reaction)
    return redirect('note-detail', note_id=note_id)

@login_required
def remove_reaction(request, note_id, reaction_id):
    note = get_object_or_404(Note, id=note_id)
    reaction = get_object_or_404(Reaction, id=reaction_id)
    note.reactions.remove(reaction)
    return redirect('note-detail', note_id=note_id)


@login_required
def toggle_pin(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    if hasattr(note, 'pin'):
        note.pin.delete()
    else:
        Pin.objects.create(note=note)
    return redirect('note-detail', note_id=note_id)

@login_required
def checklist_view(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    form = ChecklistForm()

    if request.method == "POST":
        form = ChecklistForm(request.POST)
        if form.is_valid():
            new_task = form.save(commit=False)
            new_task.note = note
            new_task.save()
            return redirect('checklist', note_id=note.id)

    return render(request, 'notes/checklist.html', {'note': note, 'form': form})


@login_required
def complete_all_tasks(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    note.checklist.update(completed=True)
    return redirect('note-detail', note_id=note.id)


@login_required
def delete_all_tasks(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    note.checklist.all().delete()
    return redirect('note-detail', note_id=note.id)

@login_required
def update_task(request, item_id):
    task = get_object_or_404(Checklist, id=item_id)
    
    if request.method == "POST":
        new_text = request.POST.get("task")
        if new_text.strip():
            task.task = new_text
            task.save()
        return redirect('note-detail', note_id=task.note.id)

    return render(request, 'notes/update_task.html', {"task": task})


def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('note-index')
        else:
            error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'signup.html', context)