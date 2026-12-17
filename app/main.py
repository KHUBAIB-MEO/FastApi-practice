from fastapi import FastAPI, Response, status, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from random import randrange
from sqlalchemy.orm import Session
import psycopg
import time
from psycopg.rows import dict_row
from . import models
from .database import engine, get_db


models.Base.metadata.create_all(bind = engine)

app = FastAPI()





class Post(BaseModel):
    title: str
    content: str
    published: bool = True

class UpdatePost(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None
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
@app.get("/", status_code=status.HTTP_200_OK)
def get_post(db:Session = Depends(get_db)):

    post = db.query(models.Post).all()
    return {"data" : post}


# ------------------------------- CREATE POST -------------------------------

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post, db:Session = Depends(get_db) ):
    new_post = models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return{"data" : new_post}


# ------------------------------- GET POST WITH ID -------------------------------
@app.get("/post/{id}", status_code=status.HTTP_200_OK)
def get_post_by_id(id: int, db:Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    return {"data" : post}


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
@app.put("/post/{id}", status_code=status.HTTP_200_OK)
def update_post(id:int, post:Post, db:Session = Depends(get_db)):
    updated_post = db.query(models.Post).filter(models.Post.id == id).first() 
    if updated_post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post = post.model_dump()

    for key, value in new_post.items():
        setattr(updated_post, key, value)

    db.commit()
    db.refresh(updated_post)
    return{"data": updated_post}    

# ------------------------------- PARTIAL UPDATE POST (PATCH)  -------------------------------
@app.patch("/post/{id}", status_code=status.HTTP_200_OK)
def update_post_fields(id:int, post:UpdatePost, db:Session = Depends(get_db)):
    updated_post = db.query(models.Post).filter(models.Post.id == id).first() 
    if updated_post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post = post.model_dump(exclude_unset=True)
    for key, value in new_post.items():
        setattr(updated_post, key, value)
    
    db.commit()
    db.refresh(updated_post)
    return{"data": updated_post}