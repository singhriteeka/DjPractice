from django.urls import path
from . import views

urlpatterns = [
    path('', views.bootstrap, name='bootstrap'),
    path('tcss',views.tailwindcss,name='tailwindcss')
]
