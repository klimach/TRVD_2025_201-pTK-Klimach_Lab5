from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    first_name: str
    last_name: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    password: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserResponseDetailed(BaseModel):
    id: int
    username: str
    email: str
    first_name: str
    last_name: str
    created_at: datetime
    followers_count: int = 0
    following_count: int = 0

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)

class PostUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)

class PostResponse(BaseModel):
    id: int
    content: str
    image_path: Optional[str]
    created_at: datetime
    author: UserResponse

    class Config:
        from_attributes = True

class PostResponseDetailed(BaseModel):
    id: int
    content: str
    image_path: Optional[str]
    created_at: datetime
    author: UserResponse
    likes_count: int = 0
    comments_count: int = 0
    is_liked: bool = False

    class Config:
        from_attributes = True

class CommentCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=2000)
    parent_id: Optional[int] = None

class CommentUpdate(BaseModel):
    content: str = Field(..., min_length=1, max_length=2000)

class CommentResponse(BaseModel):
    id: int
    post_id: int
    content: str
    created_at: datetime
    author: UserResponse
    parent_id: Optional[int] = None

    class Config:
        from_attributes = True

class CommentResponseDetailed(BaseModel):
    id: int
    post_id: int
    content: str
    created_at: datetime
    author: UserResponse
    parent_id: Optional[int] = None
    likes_count: int = 0
    is_liked: bool = False

    class Config:
        from_attributes = True
