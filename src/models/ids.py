import itertools

_counter = itertools.count(1)


def next_id(prefix: str) -> str:
    return f"{prefix}_{next(_counter)}"
