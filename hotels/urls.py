from django.urls import path
from . import views

urlpatterns = [
    path('', views.HotelListView.as_view(), name='hotel_list'),
    path('<int:pk>/', views.HotelDetailView.as_view(), name='hotel_detail'),
]
