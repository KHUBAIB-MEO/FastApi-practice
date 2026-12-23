from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy.orm import Session
import psycopg
import time
from psycopg.rows import dict_row
from . import models, schemas, utils
from .database import engine, get_db
from typing import List
from sqlalchemy.exc import IntegrityError


models.Base.metadata.create_all(bind = engine)

app = FastAPI()


while True:
    try:
        conn  = psycopg.connect(dbname= "fastapi", user= "postgres", password = "Khubaib(0)", row_factory=dict_row)
        cursor = conn.cursor()
        print("Database connection successfully")
        break
    except Exception as error:
        print(f"Database connection failed {error}")
        time.sleep(2)


# ------------------------------- GET ALL POST -------------------------------
@app.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.PostResponse])
def get_post(db:Session = Depends(get_db)):

    post = db.query(models.Post).all()
    return post


# ------------------------------- CREATE POST -------------------------------

@app.post("/posts", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_post(post: schemas.Post, db:Session = Depends(get_db) ):
    new_post = models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# ------------------------------- GET POST WITH ID -------------------------------
@app.get("/post/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def get_post_by_id(id: int, db:Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    return post


# ------------------------------- DELETE POST  -------------------------------
@app.delete("/post/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int, db:Session = Depends(get_db)):
    deleted_post = db.query(models.Post).filter(models.Post.id == id).first()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    db.delete(deleted_post)
    db.commit()

    return None


# ------------------------------- UPDATE POST (PUT)  -------------------------------
@app.put("/post/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post(id:int, post:schemas.Post, db:Session = Depends(get_db)):
    updated_post = db.query(models.Post).filter(models.Post.id == id).first() 
    if updated_post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post = post.model_dump()

    for key, value in new_post.items():
        setattr(updated_post, key, value)

    db.commit()
    db.refresh(updated_post)
    return updated_post    

# ------------------------------- PARTIAL UPDATE POST (PATCH)  -------------------------------
@app.patch("/post/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post_fields(id:int, post:schemas.UpdatePost, db:Session = Depends(get_db)):
    updated_post = db.query(models.Post).filter(models.Post.id == id).first() 
    if updated_post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post = post.model_dump(exclude_unset=True)
    for key, value in new_post.items():
        setattr(updated_post, key, value)
    
    db.commit()
    db.refresh(updated_post)
    return updated_post

# ------------------------------- Create Users -------------------------------
@app.post("/register_user", status_code=status.HTTP_201_CREATED)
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
@app.get("/users", status_code=status.HTTP_200_OK, response_model=List[schemas.UserResponse])
def get_all_users(db: Session = Depends(get_db)):
    user = db.query(models.User).all()
    return user

# ------------------------------- Get Users By ID -------------------------------
@app.get("/user/{id}", status_code=status.HTTP_200_OK, response_model=schemas.UserResponse)
def get_user_by_id(id:int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    
    if not user: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User of id {id} not exist")

    return user