import json
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from datetime import date
from .models import Note, ScheduleEvent
from .forms import NoteForm, ScheduleEventForm


def register(request):
    if request.user.is_authenticated:
        return redirect('note_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('note_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def note_list(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/note_list.html', {'notes': notes})


@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            form.save_m2m()
            return redirect('note_detail', pk=note.pk)
    else:
        form = NoteForm()
    return render(request, 'notes/note_form.html', {'form': form, 'title': 'New Note'})


@login_required
def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    return render(request, 'notes/note_detail.html', {'note': note})


@login_required
def note_edit(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_detail', pk=note.pk)
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/note_form.html', {'form': form, 'title': 'Edit Note', 'note': note})


@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    if request.method == 'POST':
        note.delete()
        return redirect('note_list')
    return render(request, 'notes/note_confirm_delete.html', {'note': note})


@login_required
def note_graph(request):
    return render(request, 'notes/note_graph.html')


@login_required
def note_graph_data(request):
    notes = Note.objects.filter(user=request.user).prefetch_related('links')
    nodes = [
        {
            'id': n.pk,
            'title': n.title,
            'preview': n.content[:80] if n.content else '',
            'link_count': n.links.count(),
        }
        for n in notes
    ]
    node_ids = {n.pk for n in notes}
    edges = []
    seen = set()
    for n in notes:
        for linked in n.links.all():
            if linked.pk not in node_ids:
                continue
            key = tuple(sorted([n.pk, linked.pk]))
            if key not in seen:
                edges.append({'source': n.pk, 'target': linked.pk})
                seen.add(key)
    return JsonResponse({'nodes': nodes, 'edges': edges})


@login_required
def schedule_list(request):
    today = date.today()
    upcoming = ScheduleEvent.objects.filter(user=request.user, date__gte=today)
    past = ScheduleEvent.objects.filter(user=request.user, date__lt=today)
    return render(request, 'notes/schedule_list.html', {'upcoming': upcoming, 'past': past, 'today': today})


@login_required
def schedule_create(request):
    if request.method == 'POST':
        form = ScheduleEventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.user = request.user
            event.save()
            return redirect('schedule_list')
    else:
        form = ScheduleEventForm(initial={'date': date.today()})
    return render(request, 'notes/schedule_form.html', {'form': form, 'title': 'New Event'})


@login_required
def schedule_edit(request, pk):
    event = get_object_or_404(ScheduleEvent, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ScheduleEventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('schedule_list')
    else:
        form = ScheduleEventForm(instance=event)
    return render(request, 'notes/schedule_form.html', {'form': form, 'title': 'Edit Event', 'event': event})


@login_required
def schedule_delete(request, pk):
    event = get_object_or_404(ScheduleEvent, pk=pk, user=request.user)
    if request.method == 'POST':
        event.delete()
        return redirect('schedule_list')
    return render(request, 'notes/schedule_confirm_delete.html', {'event': event})
