from dataclasses import fields, is_dataclass
from typing import Any, get_args, get_origin


class ObjectMapper:

    @staticmethod
    def deserialize(data: Any, target_type: Any) -> Any:
        origin = get_origin(target_type)
        args = get_args(target_type)

        if data is None:
            return None

        if origin is list:
            item_type = args[0]
            return [
                ObjectMapper.deserialize(item, item_type)
                for item in data
            ]

        if origin is dict:
            key_type, value_type = args
            return {
                ObjectMapper.deserialize(key, key_type):
                ObjectMapper.deserialize(value, value_type)
                for key, value in data.items()
            }

        if is_dataclass(target_type):
            return ObjectMapper._map_dataclass(data, target_type)

        if target_type in (str, int, float, bool):
            return target_type(data)

        return data

    @staticmethod
    def _map_dataclass(
        data: dict[str, Any],
        model_type: type
    ) -> Any:
        field_types = {
            field.name: field.type
            for field in fields(model_type)
        }

        mapped_values = {}

        for key, field_type in field_types.items():
            if key in data:
                mapped_values[key] = ObjectMapper.deserialize(
                    data[key],
                    field_type
                )

        return model_type(**mapped_values)