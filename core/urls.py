from django.urls import path
from . import views

urlpatterns = [
    path('solicitar-vm/', views.request_vm, name='request_vm'),
]
