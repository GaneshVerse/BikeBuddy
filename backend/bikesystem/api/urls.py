from django.urls import path
from .views import get_bikes, filter_bikes

urlpatterns = [
    path('bikes/', get_bikes),
    path('bikes/filter/', filter_bikes),
]
