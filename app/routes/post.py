
from fastapi import status, HTTPException, Depends, APIRouter
from .. import schemas, models, oauth2
from typing import List, Optional
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import func



router = APIRouter(prefix="/post", tags=["Post"])

# ------------------------------- GET ALL POST -------------------------------
@router.get("/", status_code=status.HTTP_200_OK, response_model=List[schemas.PostOut])
def get_post(db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), search: Optional[str] = ""):
    
    post = db.query(
        models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(
        models.Post.title.ilike(f"%{search}%")
    ).all()
    return post


# ------------------------------- CREATE POST -------------------------------

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_post(post: schemas.Post, db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user) ):
    new_post = models.Post(user_id = current_user.id,  **post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# ------------------------------- GET POST WITH ID -------------------------------
@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostOut)
def get_post_by_id(id: int, db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post = db.query(
        models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    return post


# ------------------------------- DELETE POST  -------------------------------
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id:int, db:Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()  # Save the actual Post object here

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    if current_user.id != post.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    post_query.delete(synchronize_session=False)
    db.commit()

    return None


# ------------------------------- UPDATE POST (PUT)  -------------------------------
@router.put("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post(id: int, updated_post: schemas.Post, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    if current_user.id != post.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    post_query.update(updated_post.model_dump(), synchronize_session=False)
    db.commit()

    return post_query.first()


# ------------------------------- PARTIAL UPDATE POST (PATCH)  -------------------------------
@router.patch("/{id}", status_code=status.HTTP_200_OK, response_model=schemas.PostResponse)
def update_post_fields(id: int, updated_post: schemas.UpdatePost, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with {id} not found")

    if current_user.id != post.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

    post_query.update(
        updated_post.model_dump(exclude_unset=True), synchronize_session=False,)
    db.commit()

    return post_query.first()
