# GET /cart, POST /cart/items, PATCH /cart/items/{id}, DELETE /cart/items/{id}
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.cart_schemas import CartItemAdd, CartItemUpdate, CartOut
from app.services import cart_service

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("", response_model=CartOut)
def get_cart(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
	return cart_service.get_cart(db, user.id)


@router.post("/items", response_model=CartOut, status_code=201)
def add_item(
	data: CartItemAdd,
	db: Session = Depends(get_db),
	user: User = Depends(get_current_user),
):
	return cart_service.add_item(db, user.id, data.product_id, data.quantity)


@router.patch("/items/{item_id}", response_model=CartOut)
def update_item(
	item_id: int,
	data: CartItemUpdate,
	db: Session = Depends(get_db),
	user: User = Depends(get_current_user),
):
	return cart_service.update_item(db, user.id, item_id, data.quantity)


@router.delete("/items/{item_id}", response_model=CartOut)
def remove_item(
	item_id: int,
	db: Session = Depends(get_db),
	user: User = Depends(get_current_user),
):
	return cart_service.remove_item(db, user.id, item_id)
