from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
	email: EmailStr
	password: str = Field(min_length=8, max_length=128)
	full_name: str | None = Field(default=None, max_length=200)
	phone: str | None = Field(default=None, max_length=20)
	address: str = Field(default="", max_length=200)
	city: str = Field(default="", max_length=100)
	postal_code: str = Field(default="", max_length=20)
	terms: bool = False


class UserOut(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	id: int
	email: EmailStr
	full_name: str | None
	phone: str | None
	address: str
	city: str
	postal_code: str
	is_admin: bool


class Token(BaseModel):
	access_token: str
	token_type: str = "bearer"
