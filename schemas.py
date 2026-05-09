from pydantic import BaseModel


class UserSignup(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str


class UserResponse(BaseModel):
    id: str
    username: str


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
