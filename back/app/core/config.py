from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class Settings(BaseSettings):
	"""Configuration de l'application, lue depuis les variables CM_* / le fichier .env."""

	model_config = SettingsConfigDict(env_file=".env", env_prefix="CM_", extra="ignore")

	app_name: str = "My Commerce"

	secret_key: str
	algorithm: str = "HS256"
	access_token_minutes: int = 60

	# Format dans .env : CM_CORS_ORIGINS=["http://localhost:5173"]  (JSON)
	cors_origins: list[str] = ["http://localhost:5173"]

	postgres_host: str
	postgres_port: int = 5432
	postgres_user: str
	postgres_password: str
	postgres_db: str

	@property
	def database_url(self) -> URL:
		# URL.create échappe correctement les caractères spéciaux du mot de passe (@, /, :, %…)
		return URL.create(
			"postgresql+psycopg",
			username=self.postgres_user,
			password=self.postgres_password,
			host=self.postgres_host,
			port=self.postgres_port,
			database=self.postgres_db,
		)


@lru_cache
def get_settings() -> Settings:
	return Settings()


settings = get_settings()
