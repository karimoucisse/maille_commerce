""" Remplir la base de données avec des produits """


products = [
  {
    "id": "granny-ear-ecru-green",
    "slug": "bonnet-granny-ecru-vert",
    "color": "Écru & vert",
    "file": "beanie_green.jpg",
  },
  {
    "id": "granny-ear-sky-blue",
    "slug": "bonnet-granny-bleu-ciel",
    "color": "Bleu ciel",
    "file": "beanie_blue.jpg",
  },
  {
    "id": "granny-ear-black-orange",
    "slug": "bonnet-granny-noir-orange",
    "color": "Noir & orange",
    "file": "beanie_black_orange.jpg",
  },
  {
    "id": "granny-ear-multi",
    "slug": "bonnet-granny-multicolore",
    "color": "Multicolore",
    "file": "beanie_multi.jpg",
  },
  {
    "id": "granny-ear-pink",
    "slug": "bonnet-granny-noir-rose",
    "color": "Noir & rose",
    "file": "beanie_pink.jpg",
  },
  {
    "id": "granny-ear-blue-pink",
    "slug": "bonnet-granny-noir-bleu-rose",
    "color": "Noir, bleu & rose",
    "file": "beanie_blue_pink.jpg",
  },
  {
    "id": "granny-ear-ecru-caramel",
    "slug": "bonnet-granny-ecru-caramel",
    "color": "Écru & caramel",
    "file": "beanie_brown.jpg",
  },
  {
    "id": "granny-ear-gradient-brown",
    "slug": "bonnet-granny-degrade-marron",
    "color": "Dégradé marron",
    "file": "beanie_gradient_brown.jpg",
  },
  {
    "id": "granny-ear-gradient-blue",
    "slug": "bonnet-granny-degrade-bleu",
    "color": "Dégradé bleu",
    "file": "beanie_gradient_blue.jpg",
  },
  {
    "id": "granny-ear-purple",
    "slug": "bonnet-granny-violet",
    "color": "Violet",
    "file": "beanie_purple.jpg",
  },
  {
    "id": "granny-ear-red-black",
    "slug": "bonnet-granny-rouge-noir",
    "color": "Rouge & noir",
    "file": "beanie_red_black.jpg",
  },
  {
    "id": "granny-ear-gray",
    "slug": "bonnet-granny-gris",
    "color": "Gris",
    "file": "beanie_gray.jpg",
  },
]

PRICE = 29.99
DESCRIPTION= "Bonnet en laine crocheté main, assemblé en granny squares et surmonté de petites oreilles. Une maille chaleureuse pour affronter l'hiver avec style."
def add_products(db, products):
	from app.models.product import Product

	for product in products:
		item = {
			"slug": product["slug"],
			"name": product["slug"].replace("-", " ").capitalize(),
			"description": DESCRIPTION,
			"color": product["color"],
			"size": "unique",
			"price": PRICE,
			"stock": 0,
		}
		db.add(Product(**item))
	db.commit()

if __name__ == "__main__":
	from app.core.config import settings
	from app.db.session import SessionLocal

	db = SessionLocal()
	add_products(db, products)




