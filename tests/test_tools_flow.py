import json
from unittest.mock import Mock

from agent.tools.fake_store_tools import create_fake_store_tools
from models import Category, Product
from repositories.fake_store_repository import FakeStoreRepository


def _build_category() -> Category:
    return Category(
        id=1,
        name="electronics",
        slug="electronics",
        image="https://example.com/category.png",
        creationAt="2024-01-01T00:00:00Z",
        updatedAt="2024-01-02T00:00:00Z",
    )


def _build_product() -> Product:
    return Product(
        id=10,
        title="Laptop",
        slug="laptop",
        price=999.99,
        description="Portable computer",
        category=_build_category(),
        images=["https://example.com/product.png"],
        creationAt="2024-01-01T00:00:00Z",
        updatedAt="2024-01-02T00:00:00Z",
    )


def _get_tool(tools: list, name: str):
    return next(t for t in tools if t.name == name)


class TestProductsToolFlow:

    def test_success_payload_has_correct_structure(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_products.return_value = [_build_product()]

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_products")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is True
        assert payload["error"] is None
        assert isinstance(payload["data"], list)
        assert len(payload["data"]) == 1

    def test_success_payload_contains_product_fields(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_products.return_value = [_build_product()]

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_products")
        payload = json.loads(tool.invoke({}))
        product = payload["data"][0]

        assert product["id"] == 10
        assert product["title"] == "Laptop"
        assert product["price"] == 999.99
        assert product["category"] == "electronics"

    def test_failure_payload_on_none_products(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_products.return_value = None

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_products")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is False
        assert payload["data"] is None
        assert isinstance(payload["error"], str)
        assert len(payload["error"]) > 0

    def test_failure_payload_on_exception(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_products.side_effect = RuntimeError("connection lost")

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_products")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is False
        assert payload["data"] is None
        assert "connection lost" in payload["error"]


class TestCategoriesToolFlow:

    def test_success_payload_has_correct_structure(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_categories.return_value = [_build_category()]

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_categories")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is True
        assert payload["error"] is None
        assert isinstance(payload["data"], list)
        assert len(payload["data"]) == 1

    def test_success_payload_contains_category_fields(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_categories.return_value = [_build_category()]

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_categories")
        payload = json.loads(tool.invoke({}))
        category = payload["data"][0]

        assert category["id"] == 1
        assert category["name"] == "electronics"

    def test_failure_payload_on_none_categories(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_categories.return_value = None

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_categories")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is False
        assert payload["data"] is None
        assert isinstance(payload["error"], str)

    def test_failure_payload_on_exception(self) -> None:
        repository = Mock(spec=FakeStoreRepository)
        repository.get_categories.side_effect = RuntimeError("timeout")

        tool = _get_tool(create_fake_store_tools(repository), "get_fake_store_categories")
        payload = json.loads(tool.invoke({}))

        assert payload["success"] is False
        assert "timeout" in payload["error"]
