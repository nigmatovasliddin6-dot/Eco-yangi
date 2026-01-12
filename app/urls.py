from django.urls import path
from .views import ECOAPI

urlpatterns = [
    path('', ECOAPI.as_view())
]
