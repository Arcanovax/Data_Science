from typing import Any


def all_thing_is_obj(object: Any) -> int:
    if isinstance(object, str):
        print(f"{object} is in the kitchen : {type(object)}")
    elif isinstance(object, (dict, tuple, set, list)):
        print(f"{type(object).__name__.capitalize()} : {type(object)}")
    else:
        print("Type not found")
    return 42
