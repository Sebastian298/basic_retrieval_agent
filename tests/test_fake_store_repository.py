from unittest.mock import Mock, patch

from config import Config
from models import Category, Product
from models.http_service_response import HttpServiceResponse
from repositories.fake_store_repository import FakeStoreRepository
from services.http_service import HttpService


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


def test_repository_stores_http_service_dependency() -> None:
    http_service = Mock(spec=HttpService)

    repository = FakeStoreRepository(http_service)

    assert repository.http_service is http_service


def test_get_products_returns_content_on_success() -> None:
    http_service = Mock(spec=HttpService)
    expected_products = [build_product()]
    http_service.get.return_value = HttpServiceResponse(success=True, content=expected_products)

    with patch.object(Config, "fake_store_host", "https://fake-store.test"):
        repository = FakeStoreRepository(http_service)
        result = repository.get_products()

    assert result == expected_products
    http_service.get.assert_called_once_with(
        "https://fake-store.test/products",
        list[Product],
    )


def test_get_products_returns_none_on_failure() -> None:
    http_service = Mock(spec=HttpService)
    http_service.get.return_value = HttpServiceResponse(success=False, content=None)

    with patch.object(Config, "fake_store_host", "https://fake-store.test"):
        repository = FakeStoreRepository(http_service)
        result = repository.get_products()

    assert result is None
    http_service.get.assert_called_once_with(
        "https://fake-store.test/products",
        list[Product],
    )


def test_get_categories_returns_content_on_success() -> None:
    http_service = Mock(spec=HttpService)
    expected_categories = [build_category()]
    http_service.get.return_value = HttpServiceResponse(success=True, content=expected_categories)

    with patch.object(Config, "fake_store_host", "https://fake-store.test"):
        repository = FakeStoreRepository(http_service)
        result = repository.get_categories()

    assert result == expected_categories
    http_service.get.assert_called_once_with(
        "https://fake-store.test/products/categories",
        list[Category],
    )


def test_get_categories_returns_none_on_failure() -> None:
    http_service = Mock(spec=HttpService)
    http_service.get.return_value = HttpServiceResponse(success=False, content=None)

    with patch.object(Config, "fake_store_host", "https://fake-store.test"):
        repository = FakeStoreRepository(http_service)
        result = repository.get_categories()

    assert result is None
    http_service.get.assert_called_once_with(
        "https://fake-store.test/products/categories",
        list[Category],
    )
