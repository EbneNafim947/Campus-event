from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import AccessibilityFeature, AdjustmentRequest, Event


class EventTests(TestCase):
    def setUp(self):
        self.org = User.objects.create_user("org", password="pw-123456!")
        self.stu = User.objects.create_user("stu", password="pw-123456!")
        self.step = AccessibilityFeature.objects.create(name="Step-free access")
        self.a = Event.objects.create(title="Careers Fair", description="x", category="Careers",
                                      venue="Hall", start_time=timezone.now(), organiser=self.org)
        self.a.features.add(self.step)
        self.b = Event.objects.create(title="Film Night", description="x", category="Social",
                                      venue="Studio", start_time=timezone.now(), organiser=self.org)

    def test_list_shows_all(self):
        r = self.client.get(reverse("event_list"))
        self.assertContains(r, "Careers Fair"); self.assertContains(r, "Film Night")

    def test_filter_excludes_events_without_feature(self):
        r = self.client.get(reverse("event_list"), {"feature": self.step.id})
        self.assertContains(r, "Careers Fair"); self.assertNotContains(r, "Film Night")

    def test_unpublished_hidden(self):
        self.b.published = False; self.b.save()
        self.assertEqual(self.client.get(reverse("event_detail", args=[self.b.pk])).status_code, 404)

    def test_request_needs_login(self):
        r = self.client.get(reverse("request_adjustment", args=[self.a.pk]))
        self.assertEqual(r.status_code, 302)

    def test_student_can_request(self):
        self.client.login(username="stu", password="pw-123456!")
        self.client.post(reverse("request_adjustment", args=[self.a.pk]), {"request_type": "captions"})
        self.assertEqual(AdjustmentRequest.objects.get().status, "pending")

    def test_invalid_request_shows_error(self):
        self.client.login(username="stu", password="pw-123456!")
        r = self.client.post(reverse("request_adjustment", args=[self.a.pk]), {"request_type": ""})
        self.assertContains(r, "This field is required")

    def test_only_organiser_can_respond(self):
        req = AdjustmentRequest.objects.create(student=self.stu, event=self.a, request_type="captions")
        self.client.login(username="stu", password="pw-123456!")
        self.assertEqual(self.client.get(reverse("respond", args=[req.pk])).status_code, 404)
        self.client.login(username="org", password="pw-123456!")
        self.client.post(reverse("respond", args=[req.pk]), {"status": "approved", "response": "Booked"})
        req.refresh_from_db(); self.assertEqual(req.status, "approved")
