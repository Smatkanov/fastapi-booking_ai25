from sqlalchemy.orm import Session
from fastapi import APIRouter,HTTPException,Depends,status
from mysite.db.database import SessionLocal
from mysite.db.models import Room
from mysite.db.schema import RoomSchema
from typing import List

room_router = APIRouter(prefix='/room', tags=['Room'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@room_router.post('/create', response_model=RoomSchema)
async def create_room(room_data:RoomSchema, db:Session = Depends(get_db)):
    room_db = Room(**room_data.dict())
    db.add(room_db)
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.get('/List', response_model=List[RoomSchema])
async def get_room(db:Session = Depends(get_db)):
    room_db = db.query(Room).all()
    return room_db

@room_router.get('/detail', response_model=RoomSchema)
async def get_room(room_id:int,db:Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    return room_db

@room_router.put('/update', response_model=RoomSchema)
async def update_room(room_id:int, room_data:RoomSchema, db:Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    for room_key,room_value in room_data.dict().items():
        setattr(room_db,room_key,room_value)
    db.commit()
    db.refresh(room_db)
    return room_db

@room_router.delete('/delete', response_model=dict)
async def delete_room(room_id:int, db: Session = Depends(get_db)):
    room_db = db.query(Room).filter(Room.id == room_id).first()
    if not room_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    db.delete(room_db)
    db.commit()
    return {'message':'success deleted'}