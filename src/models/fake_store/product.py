from dataclasses import dataclass

from .category import Category

@dataclass
class Product:
    id: int
    title: str
    slug: str
    price: float
    description: str
    category: Category
    images: list[str]
    creationAt: str
    updatedAt: str
    