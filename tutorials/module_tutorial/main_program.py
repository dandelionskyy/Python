"""
main_program - 演示如何导入和使用其他Python模块

这个文件展示了多种导入my_utils模块的方式。
"""

print("=== Python模块导入演示 ===\n")

# 方式1：导入整个模块
print("1. 导入整个模块")
print("-" * 40)
import my_utils

# 使用模块中的函数和变量
print(my_utils.greet("张三"))
print(f"模块版本: {my_utils.VERSION}")
print(f"模块作者: {my_utils.AUTHOR}")

# 使用模块中的类
calc1 = my_utils.Calculator()
print(f"15 + 8 = {calc1.add(15, 8)}")
print(f"20 - 7 = {calc1.subtract(20, 7)}")
print()

# 方式2：导入特定函数和类
print("2. 导入特定函数和类")
print("-" * 40)
from my_utils import greet, calculate_area, Calculator

# 直接使用导入的函数和类（不需要模块名前缀）
print(greet("李四"))
print(f"三角形的面积: {calculate_area('triangle', base=6, height=4)}")

calc2 = Calculator()
print(f"9 × 6 = {calc2.multiply(9, 6)}")
print()

# 方式3：导入所有内容（不推荐，但需要了解）
print("3. 导入所有内容（不推荐）")
print("-" * 40)
from my_utils import *

# 可以直接使用所有函数和变量
print(greet("王五"))
print(f"25是质数吗? {is_prime(25)}")
print(f"格式化美元金额: {format_currency(99.99, 'USD')}")
print()

# 方式4：给模块起别名
print("4. 给模块起别名")
print("-" * 40)
import my_utils as utils

# 使用别名访问模块内容
print(utils.greet("赵六"))
print(f"圆的面积: {utils.calculate_area('circle', radius=3):.2f}")
print()

# 方式5：导入包中的模块（演示包结构）
print("5. 综合应用示例")
print("-" * 40)

def demonstrate_module_usage():
    """演示模块的综合使用"""
    
    # 使用不同的函数
    print("=== 函数使用演示 ===")
    print(f"问候: {my_utils.greet('小明')}")
    print(f"矩形面积 (5x4): {my_utils.calculate_area('rectangle', length=5, width=4)}")
    print(f"29是质数吗? {my_utils.is_prime(29)}")
    print(f"欧元金额: {my_utils.format_currency(1500, 'EUR')}")
    
    print("\n=== 类使用演示 ===")
    # 创建计算器实例
    calculator = my_utils.Calculator()
    
    # 执行一些计算
    operations = [
        (calculator.add, 12, 8),
        (calculator.subtract, 20, 5),
        (calculator.multiply, 7, 6),
        (calculator.divide, 15, 3)
    ]
    
    for operation, a, b in operations:
        try:
            result = operation(a, b)
            print(f"{a} {operation.__name__} {b} = {result}")
        except ValueError as e:
            print(f"错误: {e}")
    
    # 显示计算历史
    print(f"\n计算历史: {calculator.get_history()}")

# 运行演示
demonstrate_module_usage()

print("\n=== 模块信息 ===")
print(f"模块文档: {my_utils.__doc__}")
print(f"模块文件位置: {my_utils.__file__}")
print(f"模块名称: {my_utils.__name__}")

print("\n=== 演示结束 ===")
