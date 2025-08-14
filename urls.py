from django.urls import path
from . import views
urlpatterns = [
    path('image_display/',views.image_display,name='image_display'),
]