import json
from typing import Any

from langchain_core.tools import StructuredTool

from repositories.fake_store_repository import FakeStoreRepository

MAX_PRODUCTS = 20


def _build_success_payload(data: list[dict[str, Any]], total: int | None = None) -> str:
    payload: dict[str, Any] = {"success": True, "data": data, "error": None}
    if total is not None:
        payload["total"] = total
    return json.dumps(payload)


def _build_error_payload(error: str) -> str:
    return json.dumps({"success": False, "data": None, "error": error})


def _summarize_product(product) -> dict[str, Any]:
    return {
        "id": product.id,
        "title": product.title,
        "price": product.price,
        "description": product.description,
        "category": product.category.name,
    }


def _summarize_category(category) -> dict[str, Any]:
    return {
        "id": category.id,
        "name": category.name,
    }


def create_fake_store_tools(repository: FakeStoreRepository) -> list[StructuredTool]:
    def get_fake_store_products() -> str:
        try:
            products = repository.get_products()
            if products is None:
                return _build_error_payload(
                    "Unable to retrieve products from fake store repository."
                )

            total = len(products)
            summarized = [_summarize_product(p) for p in products[:MAX_PRODUCTS]]
            return _build_success_payload(summarized, total=total)
        except Exception as exc:
            return _build_error_payload(str(exc))

    def get_fake_store_categories() -> str:
        try:
            categories = repository.get_categories()
            if categories is None:
                return _build_error_payload(
                    "Unable to retrieve categories from fake store repository."
                )

            return _build_success_payload([_summarize_category(c) for c in categories])
        except Exception as exc:
            return _build_error_payload(str(exc))

    return [
        StructuredTool.from_function(
            func=get_fake_store_products,
            name="get_fake_store_products",
            description="Gets fake store products (up to 20) with id, title, price, description and category. Returns JSON with total count.",
        ),
        StructuredTool.from_function(
            func=get_fake_store_categories,
            name="get_fake_store_categories",
            description="Gets all fake store categories from repository and returns JSON.",
        ),
    ]