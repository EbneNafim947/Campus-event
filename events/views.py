from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdjustmentRequestForm, ResponseForm
from .models import AccessibilityFeature, AdjustmentRequest, Event


def event_list(request):
    events = Event.objects.filter(published=True)
    selected = [int(f) for f in request.GET.getlist("feature") if f.isdigit()]
    for f in selected:
        events = events.filter(features__id=f)
    q = request.GET.get("q", "").strip()
    if q:
        events = events.filter(title__icontains=q) | events.filter(category__icontains=q)
    return render(request, "events/event_list.html", {
        "events": events.distinct(), "features": AccessibilityFeature.objects.all(),
        "selected": selected, "q": q})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk, published=True)
    return render(request, "events/event_detail.html", {"event": event})


@login_required
def request_adjustment(request, pk):
    event = get_object_or_404(Event, pk=pk, published=True)
    form = AdjustmentRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        req = form.save(commit=False)
        req.student, req.event = request.user, event
        req.save()
        messages.success(request, "Your request has been sent to the organiser.")
        return redirect("my_requests")
    return render(request, "events/request_form.html", {"form": form, "event": event})


@login_required
def my_requests(request):
    return render(request, "events/my_requests.html",
                  {"requests": request.user.adjustment_requests.select_related("event")})


@login_required
def organiser_requests(request):
    reqs = AdjustmentRequest.objects.filter(event__organiser=request.user).select_related("event", "student")
    return render(request, "events/organiser_requests.html", {"requests": reqs})


@login_required
def respond(request, pk):
    req = get_object_or_404(AdjustmentRequest, pk=pk)
    if req.event.organiser != request.user:
        raise Http404
    form = ResponseForm(request.POST or None, instance=req)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Response saved.")
        return redirect("organiser_requests")
    return render(request, "events/respond.html", {"form": form, "req": req})


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("event_list")
    return render(request, "registration/signup.html", {"form": form})
