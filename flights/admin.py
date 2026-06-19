from django.contrib import admin
from .models import Airline, Aircraft, Flight, Seat

@admin.register(Airline)
class AirlineAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(Aircraft)
class AircraftAdmin(admin.ModelAdmin):
    list_display = ('model', 'airline', 'total_seats')
    list_filter = ('airline',)

@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ('flight_number', 'airline', 'origin_code', 'destination_code', 'departure_time', 'available_seats')
    list_filter = ('airline', 'departure_time')
    search_fields = ('flight_number', 'origin', 'destination')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('seat_number', 'flight', 'seat_class', 'is_available')
    list_filter = ('flight', 'seat_class', 'is_available')
