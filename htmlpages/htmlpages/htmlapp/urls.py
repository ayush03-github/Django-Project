from django.urls import path
from htmlapp import views

urlpatterns = [
    path('',views.index),
    path('contact',views.contact),
    path('aboutUs',views.aboutUs),
    path('dashboard',views.dashboard),
    path('result',views.result)
]