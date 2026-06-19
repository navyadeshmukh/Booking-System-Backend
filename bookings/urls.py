from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('<int:booking_id>/<str:booking_type>/payment/', views.payment_gateway, name='payment_gateway'),
    path('<int:booking_id>/<str:booking_type>/', views.booking_detail, name='booking_detail'),
    path('<int:booking_id>/<str:booking_type>/cancel/', views.cancel_booking, name='cancel_booking'),
]
