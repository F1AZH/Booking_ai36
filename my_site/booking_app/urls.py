
from rest_framework import routers
from django.urls import path, include
from .views import (CountryListAPIView, CountryDetailAPIView, UserProfileDetailAPIView,CityListAPIView, CityDetailAPIView,
                    ServiceListAPIView, HotelListAPIView, HotelDetailAPIView, RoomListAPIView, RoomDetailAPIView,
                    LoginView, LogoutView,BookingViewSet,ReviewListAPIView, ReviewDetailAPIView, ReviewCreateAPIView,
                    RegisterView, UserProfileListAPIView, HotelCreateAPIView, HotelEditAPIView, ReviewEditAPIView,
                    RoomCreateAPIView, RoomEditAPIView)


router = routers.SimpleRouter()

router.register(r'booking', BookingViewSet, basename='booking')



urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('country_list/', CountryListAPIView.as_view(), name='country-list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country-detail'),
    path('city_list/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('hotel_list/', HotelListAPIView.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel-detail'),
    path('service/', ServiceListAPIView.as_view(), name='service'),
    path('review_list/', ReviewListAPIView.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('review_create', ReviewCreateAPIView.as_view(), name='review-create'),
    path('review/<int:pk>/edit/', ReviewEditAPIView.as_view(), name='room-edit'),
    path('user_list/', UserProfileListAPIView.as_view(), name='user-list'),
    path('user/<>int:pk/', UserProfileDetailAPIView.as_view(), name='user-detail'),
    path('room_list/', RoomListAPIView.as_view(), name='room-list'),
    path('room/<>int:pk/', RoomDetailAPIView.as_view(), name='room-detail'),

    path('hotel/create/', HotelCreateAPIView.as_view(), name='hotel-create'),
    path('hotel/<int:pk>/edit/', HotelEditAPIView.as_view(), name='hotel-edit'),
    path('room/create/', RoomCreateAPIView.as_view(), name='room-create'),
    path('room/<int:pk>/edit/', RoomEditAPIView.as_view(), name='room-edit'),
]
