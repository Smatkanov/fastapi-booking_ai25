from email.policy import default

from sqlalchemy.orm import Session
from fastapi import APIRouter,HTTPException,Depends,status
from mysite.db.database import SessionLocal
from mysite.db.models import ImageHotel
from mysite.db.schema import ImageHotelSchema
from typing import List

image_hotel_router = APIRouter(prefix='/image_hotel', tags=['Image_Hotel'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@image_hotel_router.post('/create', response_model=ImageHotelSchema)
async def create_image_hotel(image_data:ImageHotelSchema, db:Session = Depends(get_db)):
    image_db = ImageHotel(**image_data.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_hotel_router.get('/List', response_model=List[ImageHotelSchema])
async def get_image(db:Session = Depends(get_db)):
    image_db = db.query(ImageHotel).all()
    return image_db

@image_hotel_router.get('/detail', response_model=ImageHotelSchema)
async def get_image(image_id:int, db:Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Myndai maalymat jok")
    return image_db

@image_hotel_router.put('/update', response_model=ImageHotelSchema)
async def update_image(image_id:int, image_data:ImageHotelSchema, db:Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    for image_key, image_value in image_data.dict().items():
        setattr(image_db, image_key,image_value)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_hotel_router.delete('/delete', response_model=dict)
async def delete_image(image_id:int, db:Session = Depends(get_db)):
    image_db = db.query(ImageHotel).filter(ImageHotel.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Myndai maalymat jok')
    db.delete(image_db)
    db.commit()
    return {'message':'success deleted'}
