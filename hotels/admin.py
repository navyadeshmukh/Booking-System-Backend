from django.contrib import admin
from .models import Hotel, HotelRoom

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'rating', 'price_per_night', 'available_rooms')
    list_filter = ('city', 'rating', 'created_at')
    search_fields = ('name', 'city', 'country')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(HotelRoom)
class HotelRoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'hotel', 'room_type', 'is_available')
    list_filter = ('hotel', 'room_type', 'is_available')
    search_fields = ('room_number', 'hotel__name')
