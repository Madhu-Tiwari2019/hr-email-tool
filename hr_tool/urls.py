from django.urls import path
from .views import hr_email_view

urlpatterns = [
    path('', hr_email_view, name='hr_email'),
]
