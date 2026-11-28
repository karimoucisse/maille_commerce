import os

# Valeurs par défaut pour que les tests tournent sans .env (doit précéder l'import de l'app)
os.environ.setdefault("CM_SECRET_KEY", "test-secret-key-test-secret-key-123")
os.environ.setdefault("CM_POSTGRES_HOST", "localhost")
os.environ.setdefault("CM_POSTGRES_USER", "test")
os.environ.setdefault("CM_POSTGRES_PASSWORD", "test")
os.environ.setdefault("CM_POSTGRES_DB", "test")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

import app.models  # noqa: E402,F401
from app.core.security import hash_password  # noqa: E402
from app.db.base import Base  # noqa: E402
from app.db.session import get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models.user import User  # noqa: E402

# SQLite en mémoire par défaut ; pour tester sur Postgres (base DÉDIÉE aux tests, elle est vidée) :
#   TEST_DATABASE_URL=postgresql+psycopg://user:pass@localhost/shop_test uv run pytest
TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL", "sqlite://")


@pytest.fixture()
def db_session():
	kwargs = {"poolclass": StaticPool, "connect_args": {"check_same_thread": False}} \
		if TEST_DATABASE_URL.startswith("sqlite") else {}
	engine = create_engine(TEST_DATABASE_URL, **kwargs)
	Base.metadata.drop_all(engine)
	Base.metadata.create_all(engine)
	Session = sessionmaker(bind=engine, autoflush=False)
	with Session() as session:
		yield session
	Base.metadata.drop_all(engine)
	engine.dispose()


@pytest.fixture()
def client(db_session):
	def override_get_db():
		yield db_session

	app.dependency_overrides[get_db] = override_get_db
	with TestClient(app) as c:
		yield c
	app.dependency_overrides.clear()


def _login(client, email, password="password123"):
	r = client.post("/api/v1/auth/login", data={"username": email, "password": password})
	assert r.status_code == 200, r.text
	return {"Authorization": f"Bearer {r.json()['access_token']}"}


@pytest.fixture()
def user_headers(client):
	r = client.post(
		"/api/v1/auth/register", json={"email": "Alice@Example.com", "password": "password123"}
	)
	assert r.status_code == 201, r.text
	return _login(client, "alice@example.com")


@pytest.fixture()
def other_headers(client):
	client.post("/api/v1/auth/register", json={"email": "bob@example.com", "password": "password123"})
	return _login(client, "bob@example.com")


@pytest.fixture()
def admin_headers(client, db_session):
	db_session.add(
		User(email="admin@example.com", hashed_password=hash_password("password123"), is_admin=True)
	)
	db_session.commit()
	return _login(client, "admin@example.com")


@pytest.fixture()
def product(client, admin_headers):
	r = client.post(
		"/api/v1/admin/products",
		headers=admin_headers,
		json={"slug": "bonnet-rouge", "name": "Bonnet", "color": "rouge", "price": 19.9, "stock": 5},
	)
	assert r.status_code == 201, r.text
	return r.json()
