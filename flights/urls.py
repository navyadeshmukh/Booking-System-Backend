from django.urls import path
from . import views

urlpatterns = [
    path('', views.FlightListView.as_view(), name='flight_list'),
    path('<int:pk>/', views.FlightDetailView.as_view(), name='flight_detail'),
]
