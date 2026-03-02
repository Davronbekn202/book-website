from django.urls import path
from .views import list_of_items, create_info

urlpatterns = [
    path('home/', list_of_items, name='main_home'),
    path('create_info/', create_info, name='create_info'),
]
