"""
math_utils - 数学工具模块

提供常用的数学计算函数。
"""

def add(a, b):
    """加法运算"""
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """除法运算"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("阶乘不能为负数")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def is_even(n):
    """判断是否为偶数"""
    return n % 2 == 0

def is_odd(n):
    """判断是否为奇数"""
    return n % 2 == 1

if __name__ == "__main__":
    # 模块测试代码
    print("math_utils模块测试:")
    print(f"5 + 3 = {add(5, 3)}")
    print(f"5的阶乘 = {factorial(5)}")
    print(f"6是偶数吗? {is_even(6)}")
