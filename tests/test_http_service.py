from dataclasses import dataclass
from unittest.mock import Mock, patch

import requests

from services.http_service import HttpService


@dataclass
class User:
    id: int
    name: str


def test_get_returns_success_response_with_mapped_content() -> None:
    service = HttpService()
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"id": "1", "name": "Ana"}

    with patch("services.http_service.requests.get", return_value=mock_response) as mock_get:
        result = service.get("https://example.com/users/1", User)

    mock_get.assert_called_once_with("https://example.com/users/1")
    assert result.success is True
    assert result.inner_exception is None
    assert isinstance(result.content, User)
    assert result.content.id == 1
    assert result.content.name == "Ana"


def test_get_returns_failure_on_http_error() -> None:
    service = HttpService()
    mock_response = Mock()
    mock_response.raise_for_status.side_effect = requests.HTTPError("404")

    with patch("services.http_service.requests.get", return_value=mock_response):
        result = service.get("https://example.com/not-found", User)

    assert result.success is False
    assert result.content is None
    assert isinstance(result.inner_exception, requests.HTTPError)


def test_get_returns_failure_on_network_error() -> None:
    service = HttpService()

    with patch(
        "services.http_service.requests.get",
        side_effect=requests.ConnectionError("network down"),
    ):
        result = service.get("https://example.com/users/1", User)

    assert result.success is False
    assert result.content is None
    assert isinstance(result.inner_exception, requests.ConnectionError)


def test_get_returns_failure_on_invalid_json() -> None:
    service = HttpService()
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.side_effect = ValueError("invalid json")

    with patch("services.http_service.requests.get", return_value=mock_response):
        result = service.get("https://example.com/users/1", User)

    assert result.success is False
    assert result.content is None
    assert isinstance(result.inner_exception, ValueError)


def test_get_returns_failure_on_deserialization_error() -> None:
    service = HttpService()
    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"not": "an-int"}

    with patch("services.http_service.requests.get", return_value=mock_response):
        result = service.get("https://example.com/value", int)

    assert result.success is False
    assert result.content is None
    assert isinstance(result.inner_exception, TypeError)
