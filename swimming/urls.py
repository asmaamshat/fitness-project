from django.urls import path
from .views import swimming_page

urlpatterns = [
    path('', swimming_page, name='swimming_page'),
]