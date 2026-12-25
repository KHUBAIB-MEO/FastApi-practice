from fastapi import FastAPI
import psycopg
import time
from psycopg.rows import dict_row
from . import models
from .database import engine, get_db
from .routes import post, user, auth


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

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

