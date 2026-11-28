"""Crée un admin ou promeut un utilisateur existant.

Usage : uv run python -m app.scripts.create_admin email@exemple.fr [mot_de_passe]
"""
import getpass
import sys

from sqlalchemy import select

from app.core.security import hash_password
from app.db.session import SessionLocal
from app.models.user import User


def main() -> None:
	if len(sys.argv) < 2:
		sys.exit(__doc__)
	email = sys.argv[1].lower()
	with SessionLocal() as db:
		user = db.scalars(select(User).where(User.email == email)).first()
		if user is None:
			password = sys.argv[2] if len(sys.argv) > 2 else getpass.getpass("Mot de passe : ")
			if len(password) < 8:
				sys.exit("Mot de passe trop court (8 caractères minimum)")
			user = User(email=email, hashed_password=hash_password(password), is_admin=True)
			db.add(user)
			print(f"Admin créé : {email}")
		else:
			user.is_admin = True
			print(f"Utilisateur promu admin : {email}")
		db.commit()


if __name__ == "__main__":
	main()
