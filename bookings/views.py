from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import HotelBooking, FlightBooking, PackageBooking

@login_required
def dashboard(request):
    is_admin = request.user.is_staff or request.user.is_superuser
    if is_admin:
        from django.contrib.auth.models import User
        hotel_bookings = HotelBooking.objects.all()
        flight_bookings = FlightBooking.objects.all()
        package_bookings = PackageBooking.objects.all()
        total_registered_users = User.objects.count()
    else:
        hotel_bookings = HotelBooking.objects.filter(user=request.user)
        flight_bookings = FlightBooking.objects.filter(user=request.user)
        package_bookings = PackageBooking.objects.filter(user=request.user)
        total_registered_users = 0
    
    context = {
        'hotel_bookings': hotel_bookings,
        'flight_bookings': flight_bookings,
        'package_bookings': package_bookings,
        'total_bookings': hotel_bookings.count() + flight_bookings.count() + package_bookings.count(),
        'total_registered_users': total_registered_users,
        'is_admin': is_admin,
    }
    return render(request, 'dashboard.html', context)

@login_required
def booking_detail(request, booking_id, booking_type):
    is_admin = request.user.is_staff or request.user.is_superuser
    if not is_admin:
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied("Only admins can view booking details.")
        
    if booking_type == 'hotel':
        booking = get_object_or_404(HotelBooking, id=booking_id)
        template = 'bookings/hotel_detail.html'
    elif booking_type == 'flight':
        booking = get_object_or_404(FlightBooking, id=booking_id)
        template = 'bookings/flight_detail.html'
    else:
        booking = get_object_or_404(PackageBooking, id=booking_id)
        template = 'bookings/package_detail.html'
    
    return render(request, template, {'booking': booking})

@login_required
def cancel_booking(request, booking_id, booking_type):
    is_admin = request.user.is_staff or request.user.is_superuser
    if booking_type == 'hotel':
        if is_admin:
            booking = get_object_or_404(HotelBooking, id=booking_id)
        else:
            booking = get_object_or_404(HotelBooking, id=booking_id, user=request.user)
    elif booking_type == 'flight':
        if is_admin:
            booking = get_object_or_404(FlightBooking, id=booking_id)
        else:
            booking = get_object_or_404(FlightBooking, id=booking_id, user=request.user)
    else:
        if is_admin:
            booking = get_object_or_404(PackageBooking, id=booking_id)
        else:
            booking = get_object_or_404(PackageBooking, id=booking_id, user=request.user)
    
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully')
        return redirect('dashboard')
    
    return render(request, 'bookings/cancel_confirmation.html', {'booking': booking, 'booking_type': booking_type})

@login_required
def payment_gateway(request, booking_id, booking_type):
    if booking_type == 'hotel':
        booking = get_object_or_404(HotelBooking, id=booking_id, user=request.user)
        item = booking.hotel
    elif booking_type == 'flight':
        booking = get_object_or_404(FlightBooking, id=booking_id, user=request.user)
        item = booking.flight
    else:
        return redirect('dashboard')

    if booking.status != 'pending':
        messages.warning(request, "This booking has already been processed.")
        return redirect('dashboard')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'cancel':
            booking.status = 'cancelled'
            booking.save()
            messages.info(request, "Payment cancelled. Booking has been cancelled.")
            return redirect('dashboard')
            
        # Check inventory availability before finalizing payment
        if booking_type == 'hotel':
            if item.available_rooms < booking.number_of_rooms:
                messages.error(request, "Sorry, rooms are no longer available.")
                booking.status = 'cancelled'
                booking.save()
                return redirect('hotel_list')
            item.available_rooms -= booking.number_of_rooms
            item.save()
        else:
            if item.available_seats < booking.number_of_passengers:
                messages.error(request, "Sorry, seats are no longer available for this flight.")
                booking.status = 'cancelled'
                booking.save()
                return redirect('flight_list')
            item.available_seats -= booking.number_of_passengers
            item.save()

        booking.status = 'confirmed'
        booking.save()
        messages.success(request, f"Payment successful! Your booking is confirmed.")
        return redirect('dashboard')

    return render(request, 'bookings/payment.html', {
        'booking': booking,
        'booking_type': booking_type,
        'item': item,
    })

