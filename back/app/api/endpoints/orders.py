# POST /orders (checkout), GET /orders, GET /orders/{id}
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.order_schemas import CheckoutRequest, OrderOut
from app.services import checkout_service, order_service

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderOut, status_code=201)
def create_order(
	data: CheckoutRequest,
	db: Session = Depends(get_db),
	user: User = Depends(get_current_user),
):
	return checkout_service.checkout(db, user.id, data)


@router.get("", response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
	return order_service.list_for_user(db, user.id)


@router.get("/{order_id}", response_model=OrderOut)
def get_order(
	order_id: int,
	db: Session = Depends(get_db),
	user: User = Depends(get_current_user),
):
	return order_service.get_for_user(db, user.id, order_id)
