from datetime import datetime
from typing import Literal
from pydantic import BaseModel, EmailStr, field_validator


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime
    model_config = {"from_attributes": True}


class PostCreate(PostBase):
    pass


class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserResponse
    model_config = {"from_attributes": True}


class PostWithVotes(Post):
    votes: int


class PostOut(BaseModel):
    post: Post
    votes: int

    class Config:
        orm_mode = True


class PostResponse(BaseModel):
    data: list[PostOut]


class PostCreateResponse(BaseModel):
    data: Post


class UserCreate(BaseModel):
    email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def password_must_fit_bcrypt(cls, password: str) -> str:
        if len(password.encode("utf-8")) > 72:
            raise ValueError("Password must be at most 72 bytes when UTF-8 encoded")
        return password


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str


class Vote(BaseModel):
    post_id: int
    dir: Literal[0, 1]


class Token(BaseModel):
    access_token: str
    token_type: str
