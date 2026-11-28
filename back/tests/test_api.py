API = "/api/v1"
SHIPPING = {
	"shipping_name": "Alice Martin",
	"shipping_address": "1 rue de Paris",
	"shipping_postal_code": "75001",
	"shipping_city": "Paris",
}


# ---------- auth
def test_register_login_me(client, user_headers):
	r = client.get(f"{API}/auth/me", headers=user_headers)
	assert r.status_code == 200
	assert r.json()["email"] == "alice@example.com"
	assert r.json()["is_admin"] is False


def test_register_duplicate_email(client, user_headers):
	r = client.post(f"{API}/auth/register", json={"email": "alice@example.com", "password": "password123"})
	assert r.status_code == 409


def test_login_wrong_password(client, user_headers):
	r = client.post(f"{API}/auth/login", data={"username": "alice@example.com", "password": "nope-nope"})
	assert r.status_code == 401


def test_me_requires_token(client):
	assert client.get(f"{API}/auth/me").status_code == 401
	assert client.get(f"{API}/auth/me", headers={"Authorization": "Bearer garbage"}).status_code == 401


# ---------- produits
def test_products_public_and_filters(client, product):
	r = client.get(f"{API}/products")
	assert r.status_code == 200 and len(r.json()) == 1
	assert client.get(f"{API}/products?color=bleu").json() == []
	assert client.get(f"{API}/products/bonnet-rouge").json()["name"] == "Bonnet"
	assert client.get(f"{API}/products/inconnu").status_code == 404


def test_admin_routes_forbidden_for_normal_user(client, user_headers):
	body = {"slug": "x", "name": "X", "color": "noir", "price": 1}
	assert client.post(f"{API}/admin/products", json=body).status_code == 401
	assert client.post(f"{API}/admin/products", json=body, headers=user_headers).status_code == 403
	assert client.get(f"{API}/admin/orders", headers=user_headers).status_code == 403


def test_admin_product_crud(client, admin_headers, product):
	pid = product["id"]
	dup = {"slug": "bonnet-rouge", "name": "Autre", "color": "noir", "price": 5}
	assert client.post(f"{API}/admin/products", json=dup, headers=admin_headers).status_code == 409

	r = client.patch(f"{API}/admin/products/{pid}", json={"price": 25, "stock": 9}, headers=admin_headers)
	assert r.status_code == 200 and r.json()["price"] == 25 and r.json()["stock"] == 9

	r = client.patch(f"{API}/admin/products/{pid}", json={"name": None}, headers=admin_headers)
	assert r.status_code == 422

	assert client.delete(f"{API}/admin/products/{pid}", headers=admin_headers).status_code == 204
	assert client.delete(f"{API}/admin/products/{pid}", headers=admin_headers).status_code == 404


# ---------- panier
def test_cart_flow(client, user_headers, product):
	assert client.get(f"{API}/cart", headers=user_headers).json()["items"] == []

	r = client.post(f"{API}/cart/items", json={"product_id": product["id"], "quantity": 2}, headers=user_headers)
	assert r.status_code == 201
	cart = r.json()
	assert cart["total_cents"] == 1990 * 2
	item_id = cart["items"][0]["id"]

	# ajouter à nouveau le même produit cumule
	r = client.post(f"{API}/cart/items", json={"product_id": product["id"], "quantity": 1}, headers=user_headers)
	assert r.json()["items"][0]["quantity"] == 3

	r = client.patch(f"{API}/cart/items/{item_id}", json={"quantity": 4}, headers=user_headers)
	assert r.json()["items"][0]["quantity"] == 4

	r = client.delete(f"{API}/cart/items/{item_id}", headers=user_headers)
	assert r.status_code == 200 and r.json()["items"] == []


def test_cart_stock_and_unknown_product(client, user_headers, product):
	r = client.post(f"{API}/cart/items", json={"product_id": product["id"], "quantity": 6}, headers=user_headers)
	assert r.status_code == 409
	r = client.post(f"{API}/cart/items", json={"product_id": 9999}, headers=user_headers)
	assert r.status_code == 404


def test_cart_item_of_other_user_is_404(client, user_headers, other_headers, product):
	r = client.post(f"{API}/cart/items", json={"product_id": product["id"]}, headers=user_headers)
	item_id = r.json()["items"][0]["id"]
	assert client.delete(f"{API}/cart/items/{item_id}", headers=other_headers).status_code == 404


# ---------- commandes
def _fill_cart(client, headers, product, qty=2):
	r = client.post(f"{API}/cart/items", json={"product_id": product["id"], "quantity": qty}, headers=headers)
	assert r.status_code == 201


def test_checkout_decrements_stock_and_empties_cart(client, user_headers, product):
	_fill_cart(client, user_headers, product, 2)
	r = client.post(f"{API}/orders", json=SHIPPING, headers=user_headers)
	assert r.status_code == 201, r.text
	order = r.json()
	assert order["status"] == "pending"
	assert order["total_cents"] == 3980
	assert order["items"][0]["product_name"] == "Bonnet"
	assert order["shipping_country"] == "FR"

	assert client.get(f"{API}/cart", headers=user_headers).json()["items"] == []
	assert client.get(f"{API}/products/bonnet-rouge").json()["stock"] == 3


def test_checkout_empty_cart(client, user_headers):
	assert client.post(f"{API}/orders", json=SHIPPING, headers=user_headers).status_code == 400


def test_checkout_insufficient_stock(client, user_headers, admin_headers, product):
	_fill_cart(client, user_headers, product, 5)
	client.patch(f"{API}/admin/products/{product['id']}", json={"stock": 1}, headers=admin_headers)
	r = client.post(f"{API}/orders", json=SHIPPING, headers=user_headers)
	assert r.status_code == 409
	assert client.get(f"{API}/products/bonnet-rouge").json()["stock"] == 1  # rien n'a bougé


def test_orders_listing_and_isolation(client, user_headers, other_headers, product):
	_fill_cart(client, user_headers, product, 1)
	oid = client.post(f"{API}/orders", json=SHIPPING, headers=user_headers).json()["id"]

	assert len(client.get(f"{API}/orders", headers=user_headers).json()) == 1
	assert client.get(f"{API}/orders", headers=other_headers).json() == []
	assert client.get(f"{API}/orders/{oid}", headers=user_headers).status_code == 200
	assert client.get(f"{API}/orders/{oid}", headers=other_headers).status_code == 404


def test_admin_order_status_and_cancel_restores_stock(client, user_headers, admin_headers, product):
	_fill_cart(client, user_headers, product, 2)
	oid = client.post(f"{API}/orders", json=SHIPPING, headers=user_headers).json()["id"]
	assert client.get(f"{API}/products/bonnet-rouge").json()["stock"] == 3

	assert len(client.get(f"{API}/admin/orders?status=pending", headers=admin_headers).json()) == 1

	r = client.patch(f"{API}/admin/orders/{oid}/status", json={"status": "delivered"}, headers=admin_headers)
	assert r.status_code == 409  # pending -> delivered interdit

	r = client.patch(f"{API}/admin/orders/{oid}/status", json={"status": "cancelled"}, headers=admin_headers)
	assert r.status_code == 200 and r.json()["status"] == "cancelled"
	assert client.get(f"{API}/products/bonnet-rouge").json()["stock"] == 5

	r = client.patch(f"{API}/admin/orders/{oid}/status", json={"status": "paid"}, headers=admin_headers)
	assert r.status_code == 409  # une commande annulée est figée
	assert client.patch(f"{API}/admin/orders/9999/status", json={"status": "paid"}, headers=admin_headers).status_code == 404


def test_health(client):
	assert client.get("/health").json() == {"status": "ok"}
