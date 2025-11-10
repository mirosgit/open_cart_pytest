from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field


class UserData(BaseModel):

    first_name: str = Field(..., min_length=2, max_length=32)
    last_name: str = Field(..., min_length=2, max_length=32)
    email: EmailStr
    telephone: str = Field(..., min_length=5, max_length=32)
    password: str = Field(..., min_length=6, max_length=20)
    subscribe_newsletter: bool = False

    @property
    def confirm_password(self) -> str:
        return self.password
