
from fastapi import status, HTTPException, Depends, APIRouter
from .. import schemas, models, oauth2
from typing import List
from ..database import get_db
from sqlalchemy.orm import Session



router = APIRouter(prefix="/post", tags=["Post"])

# ------------------------------- GET ALL POST -------------------------------
@router.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.PostResponse])
def get_post(db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):

    post = db.query(models.Post).all()
    return post


# ------------------------------- CREATE POST -------------------------------

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_post(post: schemas.Post, db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user) ):
    new_post = models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# ------------------------------- GET POST WITH ID -------------------------------
@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def get_post_by_id(id: int, db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    return post


# ------------------------------- DELETE POST  -------------------------------
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int, db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):
    deleted_post = db.query(models.Post).filter(models.Post.id == id).first()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    db.delete(deleted_post)
    db.commit()

    return None


# ------------------------------- UPDATE POST (PUT)  -------------------------------
@router.put("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post(id:int, post:schemas.Post, db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):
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
@router.patch("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post_fields(id:int, post:schemas.UpdatePost, db:Session = Depends(get_db), user_id: int = Depends(oauth2.get_current_user)):
    updated_post = db.query(models.Post).filter(models.Post.id == id).first() 
    if updated_post is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    new_post = post.model_dump(exclude_unset=True)
    for key, value in new_post.items():
        setattr(updated_post, key, value)
    
    db.commit()
    db.refresh(updated_post)
    return updated_post

