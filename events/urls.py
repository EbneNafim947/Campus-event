from django.urls import path
from . import views

urlpatterns = [
    path("", views.event_list, name="event_list"),
    path("events/<int:pk>/", views.event_detail, name="event_detail"),
    path("events/<int:pk>/request/", views.request_adjustment, name="request_adjustment"),
    path("my-requests/", views.my_requests, name="my_requests"),
    path("organiser/requests/", views.organiser_requests, name="organiser_requests"),
    path("organiser/requests/<int:pk>/", views.respond, name="respond"),
    path("signup/", views.signup, name="signup"),
]
