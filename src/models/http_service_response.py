from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class HttpServiceResponse(Generic[T]):
    def __init__(
        self,
        success: bool,
        content: Optional[T] = None,
        inner_exception: Exception | None = None
    ):
        self.success = success
        self.content = content
        self.inner_exception = inner_exception