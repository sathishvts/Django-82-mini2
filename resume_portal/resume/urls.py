from django.urls import path
from . import views

urlpatterns = [
    path('', views.resume_upload, name='resume_upload'),
    path('list/', views.resume_list, name='resume_list'),
]
