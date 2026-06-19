from django.db import models

class Hotel(models.Model):
    RATING_CHOICES = [(i, f"{i} Stars") for i in range(1, 6)]
    
    name = models.CharField(max_length=200)
    description = models.TextField()
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    address = models.TextField()
    rating = models.IntegerField(choices=RATING_CHOICES, default=3)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    available_rooms = models.IntegerField(default=10)
    amenities = models.TextField(help_text="Comma-separated list")
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-rating', '-created_at']

    def __str__(self):
        return f"{self.name} - {self.city}"

class HotelRoom(models.Model):
    ROOM_TYPES = [
        ('single', 'Single'),
        ('double', 'Double'),
        ('suite', 'Suite'),
        ('deluxe', 'Deluxe Suite'),
    ]
    
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    room_number = models.CharField(max_length=20)
    capacity = models.IntegerField(default=2)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('hotel', 'room_number')

    def __str__(self):
        return f"Room {self.room_number} - {self.get_room_type_display()}"
