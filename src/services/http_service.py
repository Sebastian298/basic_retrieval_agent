from typing import TypeVar

import requests

from helpers.object_mapper import ObjectMapper
from models.http_service_response import HttpServiceResponse

T = TypeVar("T")


class HttpService:

    def get(
        self,
        url: str,
        response_type: type[T]
    ) -> HttpServiceResponse[T]:
        try:
            response = requests.get(url)
            response.raise_for_status()

            json_data = response.json()

            mapped_data = ObjectMapper.deserialize(
                json_data,
                response_type
            )

            return HttpServiceResponse[T](
                success=True,
                content=mapped_data
            )

        except Exception as e:
            return HttpServiceResponse[T](
                success=False,
                content=None,
                inner_exception=e
            )