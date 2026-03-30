from typing import Union

Number = Union[int, float]

def add(a: Number, b: Number) -> Number:
    """两个数相加"""
    return a + b

def subtract(a: Number, b: Number) -> Number:
    """两个数相减"""
    return a - b

def multiply(a: Number, b: Number) -> Number:
    """两个数相乘"""
    return a * b

def divide(a: Number, b: Number) -> float:
    """两个数相除，除数为0时抛出ValueError"""
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b
