from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from mysite.db.database import SessionLocal
from mysite.db.models import UserProfile
from mysite.db.schema import UserProfileSchema
from typing import List

user_router = APIRouter(prefix='/user_profile', tags=['UserProfile'])

async def get_db():
    db= SessionLocal()
    try:
        yield db

    finally:
        db.close()

# @user_router.post('/create', response_model=UserProfileSchema)
# async def create_user_profile(user_profile_data: UserProfileSchema, db: Session = Depends(get_db)):
#     user_profile_db = UserProfile(**user_profile_data.dict())
#     db.add(user_profile_db)
#     db.commit()
#     db.refresh(user_profile_db)
#     return user_profile_db

@user_router.get('/List', response_model=List[UserProfileSchema])
async def get_user_profile(db:Session = Depends(get_db)):
    user_profile_db = db.query(UserProfile).all()
    return user_profile_db

@user_router.get('/detail', response_model=UserProfileSchema)
async def get_user_profile(user_profile_id:int, db:Session = Depends(get_db)):
    user_profile_db = db.query(UserProfile).filter(UserProfile.id == user_profile_id).first()
    if not user_profile_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai user jok')
    return user_profile_db

@user_router.put('/update', response_model=UserProfileSchema)
async def update_user_profile(user_id: int, user_data: UserProfileSchema, db:Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    for user_key, user_value in user_data.dict().items():
        setattr(user_db, user_key,user_value)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.delete('/delete', response_model=dict)
async def delete_user(user_id:int, db:Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Myndai maalymat jok')
    db.delete(user_db)
    db.commit()
    return {'message': 'success deleted'}

