from django import forms
from .models import Guest

class RSVPForm(forms.ModelForm):
    class Meta:
        model = Guest
        fields = ['rsvp_confirmed', 'number_of_guests', 'rsvp_message']  # fields guest can update
        widgets = {
            'rsvp_confirmed': forms.CheckboxInput(),
            'number_of_guests': forms.NumberInput(attrs={'min': 1}),
            'rsvp_message': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional message'}),
        }
        labels = {
            'rsvp_confirmed': "Will you attend?",
            'number_of_guests': "Number of guests (including you)",
            'rsvp_message': "Message / Note",
        }