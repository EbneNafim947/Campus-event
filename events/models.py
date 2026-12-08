from django.contrib.auth.models import User
from django.db import models


class AccessibilityFeature(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    category = models.CharField(max_length=60)
    venue = models.CharField(max_length=150)
    start_time = models.DateTimeField()
    organiser = models.ForeignKey(User, on_delete=models.CASCADE)
    features = models.ManyToManyField(AccessibilityFeature, blank=True)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["start_time"]

    def __str__(self):
        return self.title


class AdjustmentRequest(models.Model):
    TYPES = [("captions", "Captions"), ("bsl", "BSL interpreter"),
             ("seating", "Accessible seating"), ("quiet", "Quiet space"), ("other", "Other")]
    STATUS = [("pending", "Pending"), ("approved", "Approved"), ("declined", "Declined")]
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="adjustment_requests")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="requests")
    request_type = models.CharField(max_length=20, choices=TYPES)
    details = models.TextField(blank=True, max_length=500)
    status = models.CharField(max_length=10, choices=STATUS, default="pending")
    response = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.event}"
