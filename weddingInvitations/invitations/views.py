from django.shortcuts import render, get_object_or_404, redirect
from .models import Guest
from .forms import RSVPForm
from django.http import HttpResponse

def rsvp_view(request, guest_id):
    guest = get_object_or_404(Guest, id=guest_id)

    if request.method == 'POST':
        form = RSVPForm(request.POST, instance=guest)
        if form.is_valid():
            form.save()
            return redirect('thank_you')  # create this page later
    else:
        form = RSVPForm(instance=guest)

    return render(request, 'rsvp.html', {'form': form, 'guest': guest})

def thank_you(request):
    return render(request, 'thank_you.html')
