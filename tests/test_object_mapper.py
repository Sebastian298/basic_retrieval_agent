from dataclasses import dataclass

from helpers.object_mapper import ObjectMapper


@dataclass
class Address:
    city: str
    zip_code: int


@dataclass
class Person:
    id: int
    name: str
    address: Address


def test_deserialize_primitive_types() -> None:
    assert ObjectMapper.deserialize("10", int) == 10
    assert ObjectMapper.deserialize("3.14", float) == 3.14
    assert ObjectMapper.deserialize(1, bool) is True


def test_deserialize_list_of_ints() -> None:
    data = ["1", 2, "3"]

    result = ObjectMapper.deserialize(data, list[int])

    assert result == [1, 2, 3]


def test_deserialize_dict_values() -> None:
    data = {"a": "1", "b": 2}

    result = ObjectMapper.deserialize(data, dict[str, int])

    assert result == {"a": 1, "b": 2}


def test_deserialize_nested_dataclass() -> None:
    data = {
        "id": "7",
        "name": "Ana",
        "address": {
            "city": "Madrid",
            "zip_code": "28001",
        },
    }

    result = ObjectMapper.deserialize(data, Person)

    assert isinstance(result, Person)
    assert result.id == 7
    assert result.name == "Ana"
    assert isinstance(result.address, Address)
    assert result.address.city == "Madrid"
    assert result.address.zip_code == 28001


def test_deserialize_none_returns_none() -> None:
    assert ObjectMapper.deserialize(None, dict[str, int]) is None


def test_deserialize_ignores_extra_fields_in_dataclass_input() -> None:
    data = {
        "id": 1,
        "name": "Leo",
        "address": {
            "city": "CDMX",
            "zip_code": 12345,
            "ignored": "x",
        },
        "extra": "ignored",
    }

    result = ObjectMapper.deserialize(data, Person)

    assert result.id == 1
    assert result.name == "Leo"
    assert result.address.city == "CDMX"
    assert result.address.zip_code == 12345
