from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Khubaib%280%29@localhost/fastapi"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit= False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




# while True:
#     try:
#         conn  = psycopg.connect(dbname= "fastapi", user= "postgres", password = "Khubaib(0)", row_factory=dict_row)
#         cursor = conn.cursor()
#         print("Database connection successfully")
#         break
#     except Exception as error:
#         print(f"Database connection failed {error}")
#         time.sleep(2)