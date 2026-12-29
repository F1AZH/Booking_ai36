from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Country(models.Model):
    country_name = models.CharField(max_length=100, unique=True)
    country_image = models.ImageField(upload_to='country_images/')

    def __str__(self):
        return self.country_name


class UserProfile(AbstractUser):
    ROLE_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner')
    )
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(100)], null=True, blank=True)
    phone_number = PhoneNumberField()
    avatar = models.ImageField(upload_to='avatar_images/', null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='client')
    date_register = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} - {self.last_name}'



class City(models.Model):
    city_name = models.CharField(max_length=64, unique=True)
    city_image = models.ImageField(upload_to='city_images/')
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='city_country')

    def __str__(self):
        return self.city_name


class Service(models.Model):
    service_name = models.CharField(max_length=64)
    service_image = models.ImageField(upload_to='service_images/')

    def __str__(self):
        return self.service_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=64)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_hotel')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    hotel_star = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 6)], null=True, blank=True)
    street = models.CharField(max_length=64)
    postal_index = models.PositiveSmallIntegerField()
    hotel_map = models.URLField(null=True, blank=True)
    service = models.ManyToManyField(Service)
    description = models.TextField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return self.hotel_name

    def get_average_rating(self):
        hotel_star = self.hotel_rating.all()
        if hotel_star.exists():
            return sum(i.star for i in hotel_star) / hotel_star.count()
        return 0

    def get_count_people(self):
        return self.hotel_rating.count()


class HotelImage(models.Model):
    hotel_image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='image_hotel')


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='room_hotel')
    room_number = models.PositiveSmallIntegerField(unique=True)
    ROOM_TYPES = (
    ('люкс', 'люкс'),
    ('полулюкс', 'полулюкс'),
    ('эконом', 'эконом'),
    ('семейный', 'семейный'),
    ('одноместный', 'одноместный'),
    ('двухместный', 'двухместный'),
    )
    room_type = models.CharField(max_length=32, choices=ROOM_TYPES)
    ROOM_STATUS = (
    ('свободный', 'свободный'),
    ('забронирован', 'забронирован'),
    ('занят', 'занят'),
    )
    room_status = models.CharField(max_length=32, choices=ROOM_STATUS)
    price = models.PositiveSmallIntegerField()
    description = models.TextField()
    max_quest = models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.room_number}'


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='image_room')
    room_image = models.ImageField(upload_to='room_images/', null=True, blank=True)


class Booking(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)


class Review(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 11)], null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)



