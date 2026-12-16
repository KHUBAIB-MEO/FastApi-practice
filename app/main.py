from fastapi import FastAPI, Response, status, HTTPException
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg
import time
from psycopg.rows import dict_row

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
    cursor.execute(""" SELECT * FROM posts""")
    dbposts = cursor.fetchall()
    return {"data": dbposts }

@app.post("/posts", status_code=status.HTTP_201_CREATED)
def add_post(post: Post):
    cursor.execute(""" INSERT INTO posts (title, content, published) VALUES (%s,%s,%s) RETURNING *""", (post.title, post.content, post.published))
    new_post = cursor.fetchone()
    conn.commit()
    return {"data": new_post}

@app.get("/posts/{id}")
def get_post_by_id(id: int):
    cursor.execute(' SELECT * FROM posts WHERE "ID" = %s', (id,))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return {"data": post}

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    cursor.execute('DELETE FROM posts WHERE "ID" = %s RETURNING *', (id,))
    deleted_post = cursor.fetchone()
    
    if not deleted_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    
    conn.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.put("/posts/{id}")
def update_post(id: int, post: Post):
    cursor.execute(
    """
    UPDATE posts
    SET title = %s, content = %s, published = %s
    WHERE "ID" = %s
    RETURNING *
    """,
    (post.title, post.content, post.published, id)
)
    updated_post = cursor.fetchone()
    if not updated_post:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    conn.commit()
    return {"data": updated_post}
    

@app.patch("/posts/{id}")
def patch_post(id: int, post: UpdatePost):
    cursor.execute(
        """
        UPDATE posts
        SET 
            title = COALESCE(%s, title),
            content = COALESCE(%s, content),
            published = COALESCE(%s, published)
        WHERE "ID" = %s
        RETURNING *
        """,
        (post.title, post.content, post.published, id)
    )
    updated_post = cursor.fetchone()
    
    if not updated_post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found"
        )
        
    conn.commit()
    return {"data": updated_post}