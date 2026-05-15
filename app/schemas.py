from pydantic import BaseModel
from typing import List


class PostCreate(BaseModel):
    title: str
    content: str
    tags: List[str]
    status: str
    owner_id: int


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    tags: str
    status: str
    owner_id: int

    class Config:
        from_attributes = True
