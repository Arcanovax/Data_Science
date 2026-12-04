from typing import Any


def NULL_not_found(object: Any) -> int:
    if object is None:
        print(f"Nothing: {object} {type(object)}")
    elif isinstance(object, float):
        print(f"Cheese: {object} {type(object)}")
    elif object == 0 and not isinstance(object, bool):
        print(f"Zero: {object} {type(object)}")
    elif isinstance(object, str) and len(object) == 0:
        print(f"Empty: {object} {type(object)}")
    elif object is False:
        print(f"Fake: {object} {type(object)}")
    else:
        print("Type not Found")
    return 1
