from rest_framework import serializers
from .models import Country, UserProfile, City, Service, Hotel, HotelImage, Room, RoomImage, Booking, Review
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }




class UserProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name', 'last_name', 'avatar', 'country']


class UserProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

        def get_queryset(self):
            return UserProfile.objects.filter(id=self.request.user.id)


class CityListSerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']


class CityNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class HotelListSerializers(serializers.ModelSerializer):
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'hotel_star', 'average_rating', 'count_people']

        def get_average_rating(self, obj):
            return obj.get_average_rating()

        def get_count_people(self, obj):
            return obj.get_count_people()


class CityDetailSerializers(serializers.ModelSerializer):
    city_hotel = CityListSerializers(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'city_image', 'country', 'city_hotel']


class CountryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class CountryNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CountryDetailSerializers(serializers.ModelSerializer):
    city_country = CityListSerializers(many=True, read_only=True)
    class Meta:
        model = Country
        fields = ['country_name', 'country_image', 'city_country']


class ServiceSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'


class ServiceNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name', 'service_image']


class HotelImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']


class HotelSerializers(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'


class RoomImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room_image']


class RoomSerializers(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = '__all__'


class RoomListSerializers(serializers.ModelSerializer):
    image_room = RoomImageSerializers(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['id', 'hotel', 'room_number', 'image_room']


class RoomDetailSerializers(serializers.ModelSerializer):
    image_room = RoomImageSerializers(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['hotel', 'room_number', 'room_type', 'room_status', 'price', 'description', 'max_quest', 'image_room']


class BookingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'


class ReviewListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'user', 'text', 'rating']


class ReviewDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['user', 'text', 'rating', 'created_date']

class ReviewCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class HotelDetailSerializers(serializers.ModelSerializer):
    city = CityNameSerializers()
    country = CountryNameSerializers()
    service = ServiceNameSerializers(many=True)
    image_hotel = HotelImageSerializers(read_only=True, many=True)
    room_hotel = RoomListSerializers(read_only=True, many=True)
    review_hotel = ReviewListSerializers(read_only=True, many=True)
    average_rating = serializers.SerializerMethodField()
    count_people = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['hotel_name','image_hotel','hotel_star','city','country','street','postal_index',
                  'hotel_map','service','description','room_hotel','review_hotel','average_rating','count_people']

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


