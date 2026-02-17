import os
import time
from typing import Union

def input_int(_msg):
    _user_input = input(_msg)
    _is_valid = _user_input.isgit()
    if not _is_valid:
        print("invalid entry, retry using only digits !")
        return input_int(_msg)
    return int(_user_input)

def wait(_second):
    return time.sleep(_second)

def clear_screen():
    os.system('cls')

def wait_any_key():
    os.system('pause')

def ternary_clamp(_min : Union [int, float], _max : Union[int, float], _value : Union[int, float]):
    return _min if _value < _min else _max if _value > _max else _value