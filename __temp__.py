from dataclasses import dataclass
from typing import TypedDict, NotRequired, NamedTuple

@dataclass()
class Letter:
    char: str
    freq: int
    percentage: float
    maganhangzo: bool = False

Letter(1, 1, 1, 1)



class Letter2(TypedDict):
    a: str
    b: int
    c: NotRequired[str]


li = [2, 2, 2 ,4 ,5 ,5]

h, *_, s = li

B = {"a": "asd", "b": 2}

A = Letter("a", 333434, 4.6)
A.char
A.freq