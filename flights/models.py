from django.db import models

class Airline(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=5, unique=True)
    website = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

class Aircraft(models.Model):
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE, related_name='aircrafts')
    model = models.CharField(max_length=100)
    total_seats = models.IntegerField(default=180)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.airline.name} - {self.model}"

class Flight(models.Model):
    airline = models.ForeignKey(Airline, on_delete=models.CASCADE, related_name='flights')
    aircraft = models.ForeignKey(Aircraft, on_delete=models.SET_NULL, null=True, related_name='flights')
    flight_number = models.CharField(max_length=20, unique=True)
    
    origin = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    origin_code = models.CharField(max_length=5)
    destination_code = models.CharField(max_length=5)
    
    departure_time = models.DateTimeField()
    arrival_time = models.DateTimeField()
    duration_minutes = models.IntegerField()
    
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.IntegerField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-departure_time']

    def __str__(self):
        return f"{self.flight_number}: {self.origin_code} -> {self.destination_code}"

class Seat(models.Model):
    SEAT_CLASSES = [
        ('economy', 'Economy'),
        ('business', 'Business'),
        ('first', 'First Class'),
    ]
    
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    seat_class = models.CharField(max_length=20, choices=SEAT_CLASSES, default='economy')
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('flight', 'seat_number')

    def __str__(self):
        return f"{self.flight.flight_number} - {self.seat_number}"
