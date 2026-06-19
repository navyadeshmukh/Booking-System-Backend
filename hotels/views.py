from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Hotel
from .forms import HotelSearchForm
from bookings.models import HotelBooking
from datetime import datetime

class HotelListView(ListView):
    model = Hotel
    template_name = 'hotels/list.html'
    context_object_name = 'hotels'
    paginate_by = 12

    def get_queryset(self):
        queryset = Hotel.objects.all()
        city = self.request.GET.get('city')
        rating = self.request.GET.get('rating')
        
        if city:
            queryset = queryset.filter(city__icontains=city)
        if rating:
            queryset = queryset.filter(rating__gte=rating)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = HotelSearchForm(self.request.GET)
        return context

class HotelDetailView(DetailView):
    model = Hotel
    template_name = 'hotels/detail.html'
    context_object_name = 'hotel'

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
            
        hotel = self.get_object()
        check_in_str = request.POST.get('check_in')
        check_out_str = request.POST.get('check_out')
        guests = int(request.POST.get('guests', 1))
        rooms = int(request.POST.get('rooms', 1))
        
        try:
            check_in = datetime.strptime(check_in_str, '%Y-%m-%d').date()
            check_out = datetime.strptime(check_out_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            messages.error(request, "Invalid dates provided.")
            return redirect('hotel_detail', pk=hotel.pk)

        if check_out <= check_in:
            messages.error(request, "Check-out date must be after check-in date.")
            return redirect('hotel_detail', pk=hotel.pk)

        if hotel.available_rooms < rooms:
            messages.error(request, f"Sorry, only {hotel.available_rooms} rooms are available.")
            return redirect('hotel_detail', pk=hotel.pk)

        duration = (check_out - check_in).days
        total_price = hotel.price_per_night * duration * rooms

        booking = HotelBooking.objects.create(
            user=request.user,
            hotel=hotel,
            check_in_date=check_in,
            check_out_date=check_out,
            number_of_guests=guests,
            number_of_rooms=rooms,
            total_price=total_price,
            status='pending'
        )
        
        return redirect('payment_gateway', booking_id=booking.id, booking_type='hotel')

