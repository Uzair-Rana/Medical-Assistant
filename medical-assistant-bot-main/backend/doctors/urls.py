from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list, name='list_doctors'),
    path('<int:doctor_id>/slots/', views.doctor_slot, name='doctor_slot'),
]