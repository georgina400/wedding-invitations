from django.urls import path
from . import views

urlpatterns = [
    path('rsvp/<int:guest_id>/', views.rsvp_view, name='rsvp'),
    path('thank-you/', views.thank_you, name='thank_you'),
]