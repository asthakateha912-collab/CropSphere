from pydantic import BaseModel, EmailStr


class UserRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    contact: str
    address: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    contact: str
    role: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"