from dataclasses import dataclass

@dataclass
class Category:
    id: int
    name: str
    slug: str
    image: str
    creationAt: str
    updatedAt: str
    