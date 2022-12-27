from django.urls import path

from . import views

urlpatterns = (
    # ex: /polls/
    path('', views.index, name='index'),
    path('index', views.index, name='index'),



)
