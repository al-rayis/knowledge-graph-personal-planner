from django import forms
from .models import Note, ScheduleEvent


class NoteForm(forms.ModelForm):
    links = forms.ModelMultipleChoiceField(
        queryset=Note.objects.none(),
        required=False,
        widget=forms.CheckboxSelectMultiple,
        label="Connect to notes",
    )

    class Meta:
        model = Note
        fields = ['title', 'content', 'links']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Note title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Write your note here...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['links'].queryset = Note.objects.exclude(pk=self.instance.pk)
        else:
            self.fields['links'].queryset = Note.objects.all()


class ScheduleEventForm(forms.ModelForm):
    class Meta:
        model = ScheduleEvent
        fields = ['title', 'date', 'start_time', 'end_time', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Event title'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Optional description...'}),
        }
