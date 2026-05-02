from django.urls import path
from .views import chef_text, chef_image

urlpatterns = [
    path("text/", chef_text),
    path("image/", chef_image),
]