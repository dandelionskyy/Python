"""
my_utils - 一个实用的工具模块

这个模块包含了一些常用的工具函数，可以被其他Python文件导入和使用。
"""

# 模块级别的变量
VERSION = "1.0.0"
AUTHOR = "dandelion"

def greet(name):
    """
    问候函数
    
    参数:
        name (str): 要问候的名字
        
    返回:
        str: 问候语
    """
    return f"你好，{name}！欢迎使用my_utils模块。"

def calculate_area(shape, **kwargs):
    """
    计算不同形状的面积
    
    参数:
        shape (str): 形状类型 ('circle', 'rectangle', 'triangle')
        **kwargs: 形状参数
            - circle: radius
            - rectangle: length, width  
            - triangle: base, height
            
    返回:
        float: 面积
    """
    import math
    
    if shape == "circle":
        radius = kwargs.get('radius', 0)
        return math.pi * radius ** 2
    
    elif shape == "rectangle":
        length = kwargs.get('length', 0)
        width = kwargs.get('width', 0)
        return length * width
    
    elif shape == "triangle":
        base = kwargs.get('base', 0)
        height = kwargs.get('height', 0)
        return 0.5 * base * height
    
    else:
        raise ValueError(f"不支持的形状: {shape}")

def is_prime(n):
    """
    判断一个数是否为质数
    
    参数:
        n (int): 要判断的数字
        
    返回:
        bool: 如果是质数返回True，否则返回False
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def format_currency(amount, currency="CNY"):
    """
    格式化货币金额
    
    参数:
        amount (float): 金额
        currency (str): 货币类型
        
    返回:
        str: 格式化后的货币字符串
    """
    currency_symbols = {
        "CNY": "¥",
        "USD": "$",
        "EUR": "€",
        "GBP": "£"
    }
    
    symbol = currency_symbols.get(currency, currency)
    return f"{symbol}{amount:,.2f}"

class Calculator:
    """
    简单的计算器类
    """
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """加法运算"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """减法运算"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """乘法运算"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """除法运算"""
        if b == 0:
            raise ValueError("除数不能为零")
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result}")
        return result
    
    def get_history(self):
        """获取计算历史"""
        return self.history
    
    def clear_history(self):
        """清空计算历史"""
        self.history.clear()

# 如果这个文件被直接运行，而不是被导入，执行以下代码
if __name__ == "__main__":
    print("=== my_utils模块测试 ===")
    print(f"版本: {VERSION}")
    print(f"作者: {AUTHOR}")
    print()
    
    # 测试函数
    print(greet("测试用户"))
    print(f"圆的面积 (半径=5): {calculate_area('circle', radius=5):.2f}")
    print(f"矩形的面积 (长=4, 宽=3): {calculate_area('rectangle', length=4, width=3)}")
    print(f"17是质数吗? {is_prime(17)}")
    print(f"格式化金额: {format_currency(1234.56)}")
    
    # 测试类
    calc = Calculator()
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 × 3 = {calc.multiply(10, 3)}")
    print("计算历史:", calc.get_history())
