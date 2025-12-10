from django.urls import path
from .import views

urlpatterns= [
    path('',views.fleurs,name='fleurs')
]