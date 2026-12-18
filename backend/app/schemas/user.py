"""Schemas: the rules for data going into and out of the user API."""

from typing import Literal, Optional

from pydantic import BaseModel, EmailStr, Field, model_validator


class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    # Only patients and doctors can sign up publicly (never admins).
    role: Literal["patient", "doctor"] = "patient"
    # Doctors must say what they specialise in.
    specialization: Optional[str] = Field(default=None, max_length=100)

    @model_validator(mode="after")
    def doctor_needs_specialization(self):
        if self.role == "doctor" and not self.specialization:
            raise ValueError("Doctors must provide a specialization")
        return self


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    """What we send back about a user. Never includes the password."""

    id: int
    full_name: str
    email: EmailStr
    role: str

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut