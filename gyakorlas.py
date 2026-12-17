from collections.abc import Callable
from dataclasses import dataclass
from time import perf_counter
from typing import overload


@overload
def vmi(x: float) -> str:
    ...

@overload
def vmi(x: str) -> str:
    ...

# x: int >> x legyen integer; "-> str" output type string
def vmi(x: float | str) -> str:  
    """convert to string"""
    # x típusa már int
    y = str(x)
    return y


def atoi(s: str) -> int | None:
    try:
        return int(s)
    except ValueError:
        return None

# docstring formtatting
def atoi2(s: str) -> int:
    """converts a str to int, or ValueError.

    Returns:
        int: 

    Raises: 
        ValueError: 
    """
    return int(s)
    
type Atoi2 = Callable[[str], int]

@dataclass
class converter:
    str_to_int: Atoi2 = atoi2


for i in range(8):
    if i == 9:
        break
else:
    print("OK")

def timer(func):
    def wrapper(param):
        start = perf_counter()
        func(param)
        end = perf_counter()
        print(f"{func.__name__ } took {end-start} seconds")
    return wrapper

@timer
def hello(name):
    print(f"Hello {name}!")
    

hello("David")

