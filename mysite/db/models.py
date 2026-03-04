from .database import Base
from sqlalchemy.orm import Mapped, mapped_column,relationship
from sqlalchemy import Integer,String, Enum, ForeignKey, Text, SmallInteger,Boolean, Date
from typing import Optional,List
from enum import Enum as PyEnum
from datetime import date

class UserStatus(str, PyEnum):
    client = 'client',
    owner = 'owner'


class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    username:Mapped[str] = mapped_column(String(32), unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number:Mapped[str] = mapped_column(String)
    profile_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    status: Mapped[UserStatus] = mapped_column(Enum(UserStatus), default=UserStatus.client)
    password: Mapped[str] = mapped_column(String)

    hotel: Mapped['Hotel'] = relationship('Hotel',
                                          back_populates='user', cascade='all, delete-orphan')
    review: Mapped['Review'] = relationship('Review',
                                            back_populates='user', cascade='all,delete-orphan')
    booking_hotel: Mapped['BookingHotel'] = relationship('BookingHotel',
                                                         back_populates='user', cascade='all, delete-orphan')
    refresh_token:Mapped['RefreshToken'] = relationship('RefreshToken',
                                                        back_populates='user',cascade='all, delete-orphan')

    def __repr__(self):
        return self.username

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id:Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    token: Mapped[str] = mapped_column(String, nullable=False)
    user_id:Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='refresh_token')


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    country_name: Mapped[str] = mapped_column(String(32))
    country_image: Mapped[str] = mapped_column(String, nullable=True)

    hotel: Mapped['Hotel'] = relationship('Hotel',
                                          back_populates='country', cascade='all, delete-orphan')

    def __repr__(self):
        return self.country_name


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    city_name: Mapped[str] = mapped_column(String(32))
    city_image: Mapped[str] = mapped_column(String, nullable=True)

    hotel: Mapped['Hotel'] = relationship('Hotel',
                                          back_populates='city', cascade='all, delete-orphan')

    def __repr__(self):
        return self.city_name

class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    service_name: Mapped[str] = mapped_column(String(32))
    service_image: Mapped[str] = mapped_column(String, nullable=True)

    hotel: Mapped['Hotel'] = relationship('Hotel',
                                          back_populates='service', cascade='all, delete-orphan')

    def __repr__(self):
        return self.service_name

class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    hotel_name: Mapped[str] = mapped_column(String(60))
    hotel_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    address: Mapped[str] = mapped_column(String(62))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))



    country:Mapped['Country'] = relationship('Country', back_populates='hotel')
    city: Mapped['City'] = relationship('City', back_populates='hotel')
    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='hotel')
    service: Mapped['Service'] = relationship('Service', back_populates='hotel')

    image_hotel: Mapped['ImageHotel'] = relationship('ImageHotel',
                                                     back_populates='hotel', cascade='all, delete-orphan')
    room: Mapped[List['Room']] = relationship('Room',
                                        back_populates='hotel', cascade='all, delete-orphan')
    review: Mapped['Review'] = relationship('Review',
                                            back_populates='hotel', cascade='all, delete-orphan')
    booking_hotel: Mapped['BookingHotel'] = relationship('BookingHotel',
                                                         back_populates='hotel', cascade='all, delete-orphan')


class ImageHotel(Base):
    __tablename__ = 'image_hotel'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    image_hotel: Mapped[str] = mapped_column(String, nullable=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    hotel:Mapped['Hotel'] = relationship('Hotel', back_populates='image_hotel')




class RoomType(str, PyEnum):
    Family = "Family",
    Single = "Single",
    Double = "Double",
    Suite = "Suite"


class RoomStatus(str, PyEnum):
    Available = "Available"
    Reserved = "Reserved"






class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    room_name: Mapped[str] = mapped_column(String(32), default=0)
    room_image: Mapped[str] = mapped_column(String, nullable=True)
    room_type: Mapped[RoomType] = mapped_column(Enum(RoomType))
    room_status: Mapped[RoomStatus] = mapped_column(Enum(RoomStatus), default=RoomStatus.Available)
    price: Mapped[int] = mapped_column(SmallInteger, default=0)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))

    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='room')

    image_room: Mapped['ImageRoom'] = relationship('ImageRoom',
                                                   back_populates='room', cascade='all, delete-orphan')
    booking_hotel: Mapped['BookingHotel'] = relationship('BookingHotel',
                                                         back_populates='room', cascade='all,delete-orphan')

    def __repr__(self):
        return self.room_name


class ImageRoom(Base):
    __tablename__ = 'image_room'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    image: Mapped[str] = mapped_column(String, nullable=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))

    room: Mapped['Room'] = relationship('Room', back_populates='image_room')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    stars: Mapped[Optional[int]] = mapped_column(SmallInteger, nullable=True)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='review')
    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='review')


class BookingHotel(Base):
    __tablename__ = 'booking_hotel'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    check_in_date: Mapped[date] = mapped_column(Date)
    check_out_date: Mapped[date] = mapped_column(Date)
    grown_ups: Mapped[int] = mapped_column(SmallInteger, default=0)
    children: Mapped[int] = mapped_column(SmallInteger, default=0)

    user: Mapped['UserProfile'] = relationship('UserProfile', back_populates='booking_hotel')
    hotel: Mapped['Hotel'] = relationship('Hotel', back_populates='booking_hotel')
    room: Mapped['Room'] = relationship('Room', back_populates='booking_hotel')

