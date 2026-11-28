# POST/PATCH/DELETE /admin/products, GET /admin/orders, PATCH /admin/orders/{id}/status
from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.db.session import get_db
from app.models.order import OrderStatus
from app.schemas.order_schemas import OrderOut, OrderStatusUpdate
from app.schemas.product_schemas import ProductCreate, ProductOut, ProductUpdate
from app.services import order_service, product_service

# Toutes les routes de ce routeur exigent un admin
router = APIRouter(prefix="/admin", tags=["admin"], dependencies=[Depends(require_admin)])


@router.post("/products", response_model=ProductOut, status_code=201)
def create_product(data: ProductCreate, db: Session = Depends(get_db)):
	return product_service.create(db, data)


@router.patch("/products/{product_id}", response_model=ProductOut)
def update_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
	return product_service.update(db, product_id, data)


@router.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
	product_service.delete(db, product_id)
	return Response(status_code=204)


@router.get("/orders", response_model=list[OrderOut])
def list_orders(
	status: OrderStatus | None = None,
	limit: int = Query(50, ge=1, le=200),
	offset: int = Query(0, ge=0),
	db: Session = Depends(get_db),
):
	return order_service.list_all(db, status=status, limit=limit, offset=offset)


@router.patch("/orders/{order_id}/status", response_model=OrderOut)
def update_order_status(order_id: int, data: OrderStatusUpdate, db: Session = Depends(get_db)):
	return order_service.set_status(db, order_id, data.status)
