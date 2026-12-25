from fastapi import status, Depends, HTTPException, APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, utils, models
from sqlalchemy.exc import IntegrityError
from typing import List


router = APIRouter(prefix="/users", tags=["Users"])

# ------------------------------- Create Users -------------------------------
@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user:schemas.User, db:Session = Depends(get_db)):
    
    hashed_password = utils.password_hash(user.password)
    user.password = hashed_password
    
    new_user = models.User(**user.dict())
    
    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exists")
    return new_user


# ------------------------------- Get All Users -------------------------------
@router.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    user = db.query(models.User).all()
    return user

# ------------------------------- Get Users By ID -------------------------------
@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.UserResponse)
def get_user_by_id(id:int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User of id {id} not exist")

    return user