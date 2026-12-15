from fastapi import FastAPI, Response, status, HTTPException
from pydantic import BaseModel
from typing import Optional
from random import randrange

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    rating: Optional[int] = None

class UpdatePost(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    rating: Optional[int] = None



posts = [
    {"id": 1, "title": "beach", "content": "sea view karachi"},
    {"id": 2, "title": "Hotel", "content": "Hotel in karachi"}
]

def find_index(post_id: int):
    for i, c in enumerate(posts):
        if post_id == c["id"]:
            return i
    return None

@app.get("/posts")
def get_posts():
    return {"data": posts}

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def add_post(post: Post):
    new_post = post.model_dump()
    new_post["id"] = randrange(1, 1000000)    
    posts.append(new_post)
    return {"data": new_post}

@app.get("/posts/{id}")
def get_post_by_id(id: int):
    index = find_index(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return {"data": posts[index]}

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    index = find_index(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
def update_post(id: int, post: Post):
    index = find_index(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    new_post = post.model_dump()
    new_post["id"] = id
    posts[index] = new_post
    return {"data": new_post}

@app.patch("/posts/{id}")
def patch_post(id: int, post: UpdatePost):
    index = find_index(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Post not Found")

    updated_post = post.model_dump(exclude_unset=True)
    posts[index].update(updated_post)
    return {"data" : posts[index]}