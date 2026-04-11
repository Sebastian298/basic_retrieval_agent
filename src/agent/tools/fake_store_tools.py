import json
from dataclasses import asdict
from typing import Any

from langchain_core.tools import StructuredTool

from repositories.fake_store_repository import FakeStoreRepository


def _build_success_payload(data: list[dict[str, Any]]) -> str:
    return json.dumps({"success": True, "data": data, "error": None})


def _build_error_payload(error: str) -> str:
    return json.dumps({"success": False, "data": None, "error": error})


def create_fake_store_tools(repository: FakeStoreRepository) -> list[StructuredTool]:
    def get_fake_store_products() -> str:
        try:
            products = repository.get_products()
            if products is None:
                return _build_error_payload(
                    "Unable to retrieve products from fake store repository."
                )

            return _build_success_payload([asdict(product) for product in products])
        except Exception as exc:
            return _build_error_payload(str(exc))

    def get_fake_store_categories() -> str:
        try:
            categories = repository.get_categories()
            if categories is None:
                return _build_error_payload(
                    "Unable to retrieve categories from fake store repository."
                )

            return _build_success_payload([asdict(category) for category in categories])
        except Exception as exc:
            return _build_error_payload(str(exc))

    return [
        StructuredTool.from_function(
            func=get_fake_store_products,
            name="get_fake_store_products",
            description="Gets all fake store products from repository and returns JSON.",
        ),
        StructuredTool.from_function(
            func=get_fake_store_categories,
            name="get_fake_store_categories",
            description="Gets all fake store categories from repository and returns JSON.",
        ),
    ]