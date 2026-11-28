from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"


class ProductCreate(BaseModel):
	slug: str = Field(min_length=1, max_length=200, pattern=SLUG_PATTERN)
	name: str = Field(min_length=1, max_length=200)
	description: str | None = Field(default=None, max_length=1000)
	color: str = Field(min_length=1, max_length=100)
	size: str | None = Field(default="unique", max_length=50)
	price: float = Field(gt=0)
	stock: int = Field(default=0, ge=0)


class ProductUpdate(BaseModel):
	slug: str | None = Field(default=None, min_length=1, max_length=200, pattern=SLUG_PATTERN)
	name: str | None = Field(default=None, min_length=1, max_length=200)
	description: str | None = Field(default=None, max_length=1000)
	color: str | None = Field(default=None, min_length=1, max_length=100)
	size: str | None = Field(default=None, max_length=50)
	price: float | None = Field(default=None, gt=0)
	stock: int | None = Field(default=None, ge=0)

	@model_validator(mode="after")
	def _required_fields_not_null(self):
		# description et size peuvent être remis à null ; les autres colonnes sont NOT NULL
		for field in ("slug", "name", "color", "price", "stock"):
			if field in self.model_fields_set and getattr(self, field) is None:
				raise ValueError(f"{field} ne peut pas être null")
		return self


class ProductOut(BaseModel):
	model_config = ConfigDict(from_attributes=True)

	id: int
	slug: str
	name: str
	description: str | None
	color: str
	size: str | None
	price: float
	stock: int
	created_at: datetime
