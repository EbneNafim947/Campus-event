from datetime import timedelta
from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.utils import timezone
from events.models import AccessibilityFeature, Event


class Command(BaseCommand):
    help = "Add demo users, features and events"

    def handle(self, *args, **kwargs):
        names = ["Step-free access", "Captions", "Hearing loop", "BSL interpreter", "Quiet space", "Accessible toilet"]
        f = {n: AccessibilityFeature.objects.get_or_create(name=n)[0] for n in names}
        org, made = User.objects.get_or_create(username="organiser")
        if made:
            org.set_password("Demo-pass-123"); org.save()
        stu, made = User.objects.get_or_create(username="student")
        if made:
            stu.set_password("Demo-pass-123"); stu.save()
        now = timezone.now()
        data = [
            ("Careers Fair", "Careers", "Main Hall", 3, ["Step-free access", "Accessible toilet", "Quiet space"]),
            ("Film Night", "Social", "Studio 2", 5, ["Captions"]),
            ("Guest Lecture: AI Ethics", "Academic", "Lecture Theatre 1", 7, ["Step-free access", "Captions", "Hearing loop"]),
            ("Freshers Social", "Social", "Student Union Bar", 10, []),
        ]
        for title, cat, venue, days, feats in data:
            e, _ = Event.objects.get_or_create(title=title, defaults=dict(
                description=f"{title} at {venue}.", category=cat, venue=venue,
                start_time=now + timedelta(days=days), organiser=org))
            e.features.set([f[x] for x in feats])
        self.stdout.write("Demo data added. Logins: student / organiser, password Demo-pass-123")
