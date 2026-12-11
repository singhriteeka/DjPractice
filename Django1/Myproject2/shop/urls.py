from django.urls import path
from . import views

urlpatterns = [
    path("",views.shop_view),
    path("home/",views.home_view)
]
