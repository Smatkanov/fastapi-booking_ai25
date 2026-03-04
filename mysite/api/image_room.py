from sqlalchemy.orm import Session
from fastapi import APIRouter,HTTPException,Depends,status
from mysite.db.database import SessionLocal
from mysite.db.models import ImageRoom
from mysite.db.schema import ImageRoomSchema
from typing import List

image_room_router = APIRouter(prefix='/image_room', tags=['Image_Room'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@image_room_router.post('/create', response_model=ImageRoomSchema)
async def create_image_room(image_data:ImageRoomSchema, db:Session = Depends(get_db)):
    image_db = ImageRoom(**image_data.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_room_router.get('/List', response_model=List[ImageRoomSchema])
async def get_image_room(db: Session = Depends(get_db)):
    image_db = db.query(ImageRoom).all()
    return image_db

@image_room_router.get('/detail', response_model=ImageRoomSchema)
async def get_image(image_id:int, db:Session = Depends(get_db)):
    image_db = db.query(ImageRoom).filter(ImageRoom.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Myndai maalymat jok')
    return image_db

@image_room_router.put('/update', response_model=ImageRoomSchema)
async def update_image(image_id:int, image_data:ImageRoomSchema, db:Session = Depends(get_db)):
    image_db = db.query(ImageRoom).filter(ImageRoom.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    for image_key, image_value in image_data.dict().items():
        setattr(image_db,image_key,image_value)
    db.commit()
    db.refresh(image_db)
    return image_db

@image_room_router.delete('/delete', response_model=dict)
async def delete_image_room(image_id:int, db:Session = Depends(get_db)):
    image_db = db.query(ImageRoom).filter(ImageRoom.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Myndai maalymat jok')
    db.delete(image_db)
    db.commit()
    return {'message':'success deleted'}
