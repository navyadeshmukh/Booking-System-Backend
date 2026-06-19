from django.contrib import admin
from .models import HotelBooking, FlightBooking, PackageBooking

@admin.register(HotelBooking)
class HotelBookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'hotel', 'check_in_date', 'status', 'total_price')
    list_filter = ('status', 'booking_date', 'hotel')
    search_fields = ('user__username', 'hotel__name')
    readonly_fields = ('booking_date', 'updated_at')

@admin.register(FlightBooking)
class FlightBookingAdmin(admin.ModelAdmin):
    list_display = ('booking_reference', 'user', 'flight', 'status', 'total_price')
    list_filter = ('status', 'booking_date', 'flight')
    search_fields = ('user__username', 'booking_reference')
    readonly_fields = ('booking_date', 'updated_at')

@admin.register(PackageBooking)
class PackageBookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_price')
    list_filter = ('status', 'booking_date')
    search_fields = ('user__username',)
    readonly_fields = ('booking_date', 'updated_at')
