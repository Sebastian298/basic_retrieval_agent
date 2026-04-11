from services.http_service import HttpService
from models import Product, Category
from config import Config


class FakeStoreRepository:

    def __init__(self, http_service: HttpService) -> None:
        self.http_service = http_service

    def get_products(self) -> list[Product] | None:
        response = self.http_service.get(
            f"{Config.fake_store_host}/products",
            list[Product]
        )

        if response.success:
            return response.content
        else:
            return None

    def get_categories(self) -> list[Category] | None:
        response = self.http_service.get(
            f"{Config.fake_store_host}/products/categories",
            list[Category]
        )

        if response.success:
            return response.content
        else:
            return None