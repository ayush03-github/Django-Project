from django.urls import path
from calculatorapp import views

urlpatterns = [
    path('',views.calci),
    path('result',views.result),
]
