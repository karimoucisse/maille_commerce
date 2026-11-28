# Shop API (FastAPI + PostgreSQL)

## Démarrage

```bash
cp .env.example .env           # puis renseigne CM_SECRET_KEY et le mot de passe
docker compose up -d db        # base de données
uv sync
uv run alembic upgrade head    # crée les tables
uv run python -m app.scripts.create_admin toi@exemple.fr   # premier compte admin
uv run fastapi dev app/main.py # http://localhost:8000/docs
```

Tout dans Docker : `docker compose up -d --build` (les migrations sont appliquées au démarrage).

## Tests

```bash
uv run pytest                                  # SQLite en mémoire
TEST_DATABASE_URL=postgresql+psycopg://user:pass@localhost/shop_test uv run pytest   # Postgres (base dédiée : elle est vidée)
```

## Routes (préfixe `/api/v1`)

| Méthode | Route | Accès |
|---|---|---|
| POST | `/auth/register`, `/auth/login` | public |
| GET | `/auth/me` | connecté |
| GET | `/products`, `/products/{slug}` | public |
| GET / POST | `/cart`, `/cart/items` | connecté |
| PATCH / DELETE | `/cart/items/{id}` | connecté |
| POST / GET | `/orders`, `/orders/{id}` | connecté |
| POST / PATCH / DELETE | `/admin/products[/{id}]` | admin |
| GET | `/admin/orders?status=` | admin |
| PATCH | `/admin/orders/{id}/status` | admin |

Le login est un formulaire OAuth2 (`username` = l'email, `password`).

## Migrations

```bash
uv run alembic revision --autogenerate -m "description"
uv run alembic upgrade head
```
Le schéma n'est géré que par Alembic (il n'y a plus de `create_all` au démarrage).
