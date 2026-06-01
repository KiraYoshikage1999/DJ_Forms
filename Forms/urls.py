from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index, name='form_page'),
    path('show/', views.Show, name='simple_form')
]