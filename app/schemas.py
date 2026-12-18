from pydantic import BaseModel, ConfigDict
from typing import Optional

class Post(BaseModel):
    title: str
    content: str
    published: bool = True

class UpdatePost(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None


class PostResponse(BaseModel):
    title: str
    content: str
    published: bool = True
    model_config = ConfigDict(from_attributes=True)