from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Flight
from .forms import FlightSearchForm
from bookings.models import FlightBooking
import random
import string

class FlightListView(ListView):
    model = Flight
    template_name = 'flights/list.html'
    context_object_name = 'flights'
    paginate_by = 10

    def get_queryset(self):
        queryset = Flight.objects.all()
        origin = self.request.GET.get('origin')
        destination = self.request.GET.get('destination')
        
        if origin:
            queryset = queryset.filter(origin__icontains=origin)
        if destination:
            queryset = queryset.filter(destination__icontains=destination)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = FlightSearchForm(self.request.GET)
        return context

class FlightDetailView(DetailView):
    model = Flight
    template_name = 'flights/detail.html'
    context_object_name = 'flight'

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
            
        flight = self.get_object()
        passengers = int(request.POST.get('passengers', 1))
        
        if passengers <= 0:
            messages.error(request, "Number of passengers must be at least 1.")
            return redirect('flight_detail', pk=flight.pk)
            
        if flight.available_seats < passengers:
            messages.error(request, f"Sorry, only {flight.available_seats} seats are available.")
            return redirect('flight_detail', pk=flight.pk)

        total_price = flight.price * passengers
        
        # Generate a unique booking reference
        while True:
            booking_ref = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            if not FlightBooking.objects.filter(booking_reference=booking_ref).exists():
                break

        booking = FlightBooking.objects.create(
            user=request.user,
            flight=flight,
            number_of_passengers=passengers,
            total_price=total_price,
            booking_reference=booking_ref,
            status='pending'
        )
        
        return redirect('payment_gateway', booking_id=booking.id, booking_type='flight')

