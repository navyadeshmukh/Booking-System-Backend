from django.core.management.base import BaseCommand
from faker import Faker
from flights.models import Airline, Aircraft, Flight, Seat
from datetime import datetime, timedelta
import random

fake = Faker()

class Command(BaseCommand):
    help = 'Generate sample flight data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample airlines and flights...')
        
        # Clear existing flight-related data
        Seat.objects.all().delete()
        Flight.objects.all().delete()
        Aircraft.objects.all().delete()
        Airline.objects.all().delete()
        
        airlines_data = [
            ('American Airlines', 'AA'),
            ('Delta Airlines', 'DL'),
            ('United Airlines', 'UA'),
            ('Southwest Airlines', 'SW'),
            ('Air France', 'AF'),
            ('British Airways', 'BA'),
            ('Lufthansa', 'LH'),
        ]
        
        # Create airlines
        airlines = []
        for name, code in airlines_data:
            airline, _ = Airline.objects.get_or_create(
                code=code,
                defaults={'name': name, 'website': f'https://www.{code.lower()}.com'}
            )
            airlines.append(airline)
        
        # Create aircrafts
        aircraft_models = [
            ('Boeing 737', 180),
            ('Boeing 777', 350),
            ('Airbus A380', 500),
            ('Airbus A320', 180),
            ('Embraer E190', 100),
        ]
        
        aircrafts = []
        for model, seats in aircraft_models:
            for airline in airlines[:len(airlines)//2]:
                aircraft = Aircraft.objects.create(
                    airline=airline,
                    model=model,
                    total_seats=seats
                )
                aircrafts.append(aircraft)
        
        # Create flights
        cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Miami', 'Paris', 'London', 'Tokyo', 'Sydney', 'Dubai']
        city_codes = ['NYC', 'LAX', 'ORD', 'IAH', 'MIA', 'CDG', 'LHR', 'NRT', 'SYD', 'DXB']
        
        base_date = datetime.now() + timedelta(days=1)
        
        for i in range(30):
            origin_idx = i % len(cities)
            destination_idx = (i + random.randint(1, 5)) % len(cities)
            
            departure = base_date + timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
            duration = random.randint(60, 900)
            arrival = departure + timedelta(minutes=duration)
            
            flight = Flight.objects.create(
                airline=random.choice(airlines),
                aircraft=random.choice(aircrafts),
                flight_number=f"{random.choice(airlines).code}{random.randint(100, 9999)}",
                origin=cities[origin_idx],
                destination=cities[destination_idx],
                origin_code=city_codes[origin_idx],
                destination_code=city_codes[destination_idx],
                departure_time=departure,
                arrival_time=arrival,
                duration_minutes=duration,
                price=round(random.uniform(50, 800), 2),
                available_seats=random.randint(10, 150)
            )
            
            # Create seats for the flight
            seat_classes = ['economy', 'business', 'first']
            seat_count = {'economy': 150, 'business': 30, 'first': 10}
            
            row_start = 1
            for seat_class in seat_classes:
                count = seat_count.get(seat_class, 0)
                for j in range(count):
                    row = row_start + (j // 6)
                    col = chr(65 + (j % 6))
                    
                    Seat.objects.create(
                        flight=flight,
                        seat_number=f"{row}{col}",
                        seat_class=seat_class,
                        is_available=random.choice([True, True, True, False])
                    )
                row_start += (count + 5) // 6
        
        self.stdout.write(self.style.SUCCESS('Successfully created sample flights'))
