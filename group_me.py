from typing import Callable


def mod_three(num: int) -> int:
    """calculates mod 3 of numb"""
    return num % 3


def group(f: Callable, x: list) -> dict:
    """
    Returns a dictionary where each key contains all the ways
    to get it from the function, from the given list of inputs
    """
    out: dict = {}
    for val in x:
        calc = f(val)
        if calc in out.keys():
            out[calc] += [val]
        else:
            out[calc] = [val]
    return out


def main() -> None:
    print('group(mod_three, [1, 3, 4, 5, 7, 9])')
    print(group(mod_three, [1, 3, 4, 5, 7, 9]))


if __name__ == "__main__":
    main()
