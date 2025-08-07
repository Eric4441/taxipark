from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add-driver/', views.add_driver, name='add_driver'),
    path('add-order/', views.add_order, name='add_order'),
]

