from sqlalchemy.orm import Session
from fastapi import APIRouter,HTTPException,Depends,status
from mysite.db.database import SessionLocal
from mysite.db.models import BookingHotel
from mysite.db.schema import BookingHotelSchema
from typing import List

booking_hotel_router = APIRouter(prefix='/booking_hotel', tags=['Booking_Hotel'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@booking_hotel_router.post('/create', response_model=BookingHotelSchema)
async def create_booking_hotel(booking_data:BookingHotelSchema, db:Session = Depends(get_db)):
    booking_db = BookingHotel(**booking_data.dict())
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db

@booking_hotel_router.get('/List', response_model=List[BookingHotelSchema])
async def get_booking_hotel(db:Session = Depends(get_db)):
    booking_db = db.query(BookingHotel).all()
    return booking_db

@booking_hotel_router.get('/detail', response_model=BookingHotelSchema)
async def get_booking_hotel_(booking_id:int, db:Session = Depends(get_db)):
    booking_db = db.query(BookingHotel).filter(BookingHotel.id == booking_id).first()
    if not booking_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    return booking_db

@booking_hotel_router.put('/update', response_model=BookingHotelSchema)
async def update_booking_hotel(booking_id:int, booking_data:BookingHotelSchema, db:Session = Depends(get_db)):
    booking_db = db.query(BookingHotel).filter(BookingHotel.id == booking_id).first()
    if not booking_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    for booking_key,booking_value in booking_data.dict().items():
        setattr(booking_db,booking_key,booking_value)
    db.commit()
    db.refresh(booking_db)
    return booking_db

@booking_hotel_router.delete('/delete', response_model=dict)
async def delete_booking_hotel(booking_id:int, db:Session = Depends(get_db)):
    booking_db = db.query(BookingHotel).filter(BookingHotel.id == booking_id).first()
    if not booking_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    db.delete(booking_db)
    db.commit()
    return {'message':'success deleted'}