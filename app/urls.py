from django.urls import path,include          
from app import views 

urlpatterns = [
    path('captain/',views.captain,name='captain'),
]