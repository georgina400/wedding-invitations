from django import forms
from .models import Guest

class RSVPForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ['name','rsvp_confirmed', 'rsvp_message']  # fields guest can update
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'rsvp_confirmed': forms.CheckboxInput(),
            'rsvp_message': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional message'}),
        }
        labels = {
            'name': "Your Name",
            'rsvp_confirmed': "Will you attend?",
            'number_of_guests': "Number of guests (including you)",
            'rsvp_message': "Message / Note",
        }