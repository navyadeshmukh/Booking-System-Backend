from django.core.management.base import BaseCommand
from faker import Faker
from hotels.models import Hotel, HotelRoom
import random

fake = Faker()

class Command(BaseCommand):
    help = 'Generate sample hotel data'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample hotels...')
        
        # Clear existing hotels and rooms
        HotelRoom.objects.all().delete()
        Hotel.objects.all().delete()
        
        cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Miami', 'Boston', 'Paris', 'London', 'Tokyo']
        countries = ['USA', 'USA', 'USA', 'USA', 'USA', 'USA', 'USA', 'France', 'UK', 'Japan']
        amenities = [
            'WiFi', 'Swimming Pool', 'Gym', 'Restaurant', 'Bar', 'Spa', 
            'Air Conditioning', 'Room Service', 'Parking', 'Concierge'
        ]
        
        for i in range(15):
            idx = i % len(cities)
            hotel = Hotel.objects.create(
                name=f"{fake.company()} Hotel",
                description=fake.paragraph(nb_sentences=4),
                city=cities[idx],
                country=countries[idx],
                address=fake.address(),
                rating=random.randint(3, 5),
                price_per_night=round(random.uniform(50, 300), 2),
                available_rooms=random.randint(5, 20),
                amenities=', '.join(random.sample(amenities, k=random.randint(3, 7))),
                image_url=''
            )
            
            # Create rooms for each hotel
            room_types = ['single', 'double', 'suite', 'deluxe']
            for j in range(random.randint(5, 15)):
                HotelRoom.objects.create(
                    hotel=hotel,
                    room_type=random.choice(room_types),
                    room_number=f"{hotel.id}{j:03d}",
                    capacity=random.randint(1, 4),
                    is_available=random.choice([True, True, True, False])
                )
        
        self.stdout.write(self.style.SUCCESS('Successfully created sample hotels'))
