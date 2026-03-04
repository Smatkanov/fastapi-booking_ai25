from pydantic import BaseModel
from .models import RoomType,RoomStatus, UserStatus
from typing import Optional
from datetime import date


class UserProfileSchema(BaseModel):
    age: int | None
    username:str
    phone_number: str
    profile_image: Optional[str]
    status: UserStatus

class RegisterSchema(BaseModel):
    username: str
    phone_number: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class CountrySchema(BaseModel):
    country_name: str
    country_image: str

class CitySchema(BaseModel):
    city_name: str
    city_image: str

class ServiceSchema(BaseModel):
    service_name: str
    service_image: str

class HotelSchema(BaseModel):
    hotel_name: str
    hotel_image: str | None
    address: str
    description: Optional[str]
    service_id: int
    user_id: int
    country_id: int
    city_id: int

class ImageHotelSchema(BaseModel):
    image_hotel: str
    hotel_id: int

class RoomSchema(BaseModel):
    room_name: str
    room_image: str
    room_type: RoomType
    room_status: RoomStatus
    price: int
    hotel_id: int

class ImageRoomSchema(BaseModel):
    image: str
    room_id: int

class ReviewShema(BaseModel):
    user_id: int
    hotel_id: int
    comment:Optional[str]
    stars: Optional[int]

class BookingHotelSchema(BaseModel):
    user_id: int
    hotel_id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    grown_ups: int
    children: int



