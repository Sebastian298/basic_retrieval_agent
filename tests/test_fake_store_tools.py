import json
from unittest.mock import Mock

from agent.tools.fake_store_tools import create_fake_store_tools
from models import Category, Product
from repositories.fake_store_repository import FakeStoreRepository


def build_category() -> Category:
    return Category(
        id=1,
        name="electronics",
        slug="electronics",
        image="https://example.com/category.png",
        creationAt="2024-01-01T00:00:00Z",
        updatedAt="2024-01-02T00:00:00Z",
    )


def build_product() -> Product:
    return Product(
        id=10,
        title="Laptop",
        slug="laptop",
        price=999.99,
        description="Portable computer",
        category=build_category(),
        images=["https://example.com/product.png"],
        creationAt="2024-01-01T00:00:00Z",
        updatedAt="2024-01-02T00:00:00Z",
    )


def _get_tool_by_name(tools: list, name: str):
    return next(tool for tool in tools if tool.name == name)


def test_products_tool_returns_success_payload() -> None:
    repository = Mock(spec=FakeStoreRepository)
    repository.get_products.return_value = [build_product()]

    tools = create_fake_store_tools(repository)
    products_tool = _get_tool_by_name(tools, "get_fake_store_products")

    result = products_tool.invoke({})
    payload = json.loads(result)

    assert payload["success"] is True
    assert payload["error"] is None
    assert payload["data"][0]["title"] == "Laptop"
    assert payload["data"][0]["category"]["name"] == "electronics"
    repository.get_products.assert_called_once_with()


def test_categories_tool_returns_success_payload() -> None:
    repository = Mock(spec=FakeStoreRepository)
    repository.get_categories.return_value = [build_category()]

    tools = create_fake_store_tools(repository)
    categories_tool = _get_tool_by_name(tools, "get_fake_store_categories")

    result = categories_tool.invoke({})
    payload = json.loads(result)

    assert payload["success"] is True
    assert payload["error"] is None
    assert payload["data"][0]["name"] == "electronics"
    repository.get_categories.assert_called_once_with()


def test_products_tool_returns_error_payload_when_repository_returns_none() -> None:
    repository = Mock(spec=FakeStoreRepository)
    repository.get_products.return_value = None

    tools = create_fake_store_tools(repository)
    products_tool = _get_tool_by_name(tools, "get_fake_store_products")

    result = products_tool.invoke({})
    payload = json.loads(result)

    assert payload["success"] is False
    assert payload["data"] is None
    assert payload["error"] == "Unable to retrieve products from fake store repository."
    repository.get_products.assert_called_once_with()


def test_categories_tool_returns_error_payload_when_repository_raises() -> None:
    repository = Mock(spec=FakeStoreRepository)
    repository.get_categories.side_effect = RuntimeError("service unavailable")

    tools = create_fake_store_tools(repository)
    categories_tool = _get_tool_by_name(tools, "get_fake_store_categories")

    result = categories_tool.invoke({})
    payload = json.loads(result)

    assert payload["success"] is False
    assert payload["data"] is None
    assert payload["error"] == "service unavailable"
    repository.get_categories.assert_called_once_with()