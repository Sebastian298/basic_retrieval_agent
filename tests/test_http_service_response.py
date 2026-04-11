from models.http_service_response import HttpServiceResponse


def test_http_service_response_defaults() -> None:
    response = HttpServiceResponse(success=True)

    assert response.success is True
    assert response.content is None
    assert response.inner_exception is None


def test_http_service_response_with_content_and_exception() -> None:
    error = ValueError("boom")
    response = HttpServiceResponse(success=False, content=None, inner_exception=error)

    assert response.success is False
    assert response.content is None
    assert response.inner_exception is error
