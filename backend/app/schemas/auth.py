"""Authentication and User Profile Pydantic schemas."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr, Field


class UserRegister(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=128)
    preferred_language: str = Field(default="English", max_length=40)
    interests: List[str] = Field(default_factory=list)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=1, max_length=128)


class UserUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    preferred_language: Optional[str] = Field(default=None, max_length=40)
    interests: Optional[List[str]] = None
    bio: Optional[str] = Field(default=None, max_length=1000)


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    preferred_language: str
    interests: List[str]
    bio: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
