from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import TasksForm
from .models import Tasks

@login_required
def notes_list(request):
    notes = Tasks.objects.filter(author=request.user).order_by('-updated_at')
    return render(request, 'notes_list.html', {'notes': notes})

@login_required
def note_detail(request, pk):
    note = get_object_or_404(Tasks, pk=pk, author=request.user)
    return render(request, 'note_detail.html', {'note': note})

@login_required
def note_create(request):
    if request.method == "POST":
        form = TasksForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.author = request.user
            note.save()
            return redirect('notes_list')
    else:
        form = TasksForm()
    return render(request, 'note_form.html', {'form': form})

@login_required
def note_update(request, pk):
    note = get_object_or_404(Tasks, pk=pk, author=request.user)
    if request.method == "POST":
        form = TasksForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('notes_list')
    else:
        form = TasksForm(instance=note)
    return render(request, 'note_form.html', {'form': form, 'object': note})

@login_required
def note_delete(request, pk):
    note = get_object_or_404(Tasks, pk=pk, author=request.user)
    if request.method == "POST":
        note.delete()
        return redirect('notes_list')
    return render(request, 'note_confirm_delete.html', {'object': note})
