from django.db import models

class Wedding(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateTimeField()  # wedding date & time
    church_location = models.CharField(max_length=255)
    reception_location = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    # Optional helper to calculate countdown
    from django.utils import timezone
    def time_until(self):
        return self.date - timezone.now()


class Guest(models.Model):
    wedding = models.ForeignKey(Wedding, on_delete=models.CASCADE, related_name="guests")
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    invited_on = models.DateTimeField(auto_now_add=True)
    rsvp_confirmed = models.BooleanField(default=False)
    number_of_guests = models.PositiveIntegerField(default=1)
    rsvp_message = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.email})"