from pydantic import BaseModel, Field, EmailStr


class UserModel(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    email: EmailStr   #str
    # ge >= , le <=
    # age: int = Field(..., ge=18, le=90)
