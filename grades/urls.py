from django.urls import path
from . import views

app_name = 'grades'

urlpatterns = [
    path('', views.home, name='home'),  # homepage
    path('add/', views.add_student, name='add_student'),
    path('list/', views.student_list, name='student_list'),
]
