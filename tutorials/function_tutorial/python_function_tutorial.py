"""
Python 函数(Function)教学教程

函数是组织好的、可重复使用的、用来实现单一或相关联功能的代码段。
"""

print("=== Python 函数(Function)基础教程 ===\n")

# 1. 基本函数定义
print("1. 基本函数定义")
print("-" * 40)

def greet():
    """简单的问候函数"""
    print("你好！欢迎学习Python函数！")

def greet_name(name):
    """带参数的问候函数"""
    print(f"你好，{name}！")

def add_numbers(a, b):
    """带返回值的函数"""
    return a + b

# 调用函数
greet()
greet_name("张三")
result = add_numbers(5, 3)
print(f"5 + 3 = {result}")
print()

# 2. 参数类型
print("2. 参数类型")
print("-" * 40)

# 位置参数
def describe_person(name, age, city):
    print(f"{name}今年{age}岁，来自{city}。")

# 关键字参数
describe_person(name="李四", age=25, city="北京")
describe_person(city="上海", age=30, name="王五")

# 默认参数
def greet_with_default(name="朋友"):
    print(f"你好，{name}！")

greet_with_default()
greet_with_default("赵六")

# 可变参数 (*args)
def sum_numbers(*args):
    """计算任意数量数字的和"""
    total = 0
    for num in args:
        total += num
    return total

print(f"1+2+3 = {sum_numbers(1, 2, 3)}")
print(f"1+2+3+4+5 = {sum_numbers(1, 2, 3, 4, 5)}")

# 关键字可变参数 (**kwargs)
def print_info(**kwargs):
    """打印任意关键字参数"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="张三", age=25, city="北京", job="工程师")
print()

# 3. 返回值
print("3. 返回值")
print("-" * 40)

def calculate_rectangle(length, width):
    """计算矩形的面积和周长"""
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter  # 返回多个值（实际上是元组）

def find_max_min(numbers):
    """找到列表中的最大值和最小值"""
    if not numbers:
        return None, None
    return max(numbers), min(numbers)

# 使用返回值
area, perimeter = calculate_rectangle(5, 3)
print(f"矩形面积: {area}, 周长: {perimeter}")

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
max_num, min_num = find_max_min(numbers)
print(f"列表 {numbers} 中最大值: {max_num}, 最小值: {min_num}")

# 返回None的函数
def do_nothing():
    """这个函数什么都不做，默认返回None"""
    pass

result = do_nothing()
print(f"do_nothing() 返回: {result}")
print()

# 4. 作用域
print("4. 作用域")
print("-" * 40)

global_var = "我是全局变量"

def scope_demo():
    # 修改全局变量需要使用global关键字
    global global_var
    
    local_var = "我是局部变量"
    print(f"函数内部: {local_var}")
    print(f"函数内部访问全局变量: {global_var}")
    
    global_var = "我修改了全局变量"

scope_demo()
print(f"函数外部: {global_var}")
# print(local_var)  # 这会报错，因为local_var是局部变量
print()

# 5. 高阶函数
print("5. 高阶函数")
print("-" * 40)

def apply_operation(numbers, operation):
    """对列表中的每个元素应用操作"""
    return [operation(x) for x in numbers]

def square(x):
    return x ** 2

def double(x):
    return x * 2

numbers = [1, 2, 3, 4, 5]
squared = apply_operation(numbers, square)
doubled = apply_operation(numbers, double)

print(f"原列表: {numbers}")
print(f"平方后: {squared}")
print(f"翻倍后: {doubled}")

# 返回函数的函数
def create_multiplier(factor):
    """创建一个乘法器函数"""
    def multiplier(x):
        return x * factor
    return multiplier

double_func = create_multiplier(2)
triple_func = create_multiplier(3)

print(f"double_func(5) = {double_func(5)}")
print(f"triple_func(5) = {triple_func(5)}")
print()

# 6. Lambda函数
print("6. Lambda函数")
print("-" * 40)

# 简单的lambda函数
square_lambda = lambda x: x ** 2
print(f"lambda平方: {square_lambda(5)}")

# 在列表排序中使用lambda
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78}
]

# 按分数排序
sorted_students = sorted(students, key=lambda student: student["score"])
print("按分数排序:")
for student in sorted_students:
    print(f"  {student['name']}: {student['score']}")

# 在map中使用lambda
numbers = [1, 2, 3, 4, 5]
cubed = list(map(lambda x: x ** 3, numbers))
print(f"立方: {cubed}")

# 在filter中使用lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"偶数: {even_numbers}")
print()

# 7. 递归函数
print("7. 递归函数")
print("-" * 40)

def factorial(n):
    """计算阶乘（递归实现）"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def fibonacci(n):
    """计算斐波那契数列（递归实现）"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(f"5的阶乘: {factorial(5)}")
print("斐波那契数列前10项:")
for i in range(10):
    print(f"  F({i}) = {fibonacci(i)}")
print()

# 8. 装饰器
print("8. 装饰器")
print("-" * 40)

def timer_decorator(func):
    """计时装饰器"""
    def wrapper(*args, **kwargs):
        import time
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.6f}秒")
        return result
    return wrapper

def debug_decorator(func):
    """调试装饰器"""
    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        print(f"参数: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"返回值: {result}")
        return result
    return wrapper

# 使用装饰器
@timer_decorator
def slow_function():
    """模拟一个慢函数"""
    import time
    time.sleep(0.1)
    return "完成"

@debug_decorator
def multiply(a, b):
    return a * b

# 调用被装饰的函数
slow_function()
multiply(5, 3)
print()

# 9. 生成器函数
print("9. 生成器函数")
print("-" * 40)

def countdown(n):
    """倒计时生成器"""
    while n > 0:
        yield n
        n -= 1

def fibonacci_generator():
    """斐波那契数列生成器"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print("倒计时:")
for number in countdown(5):
    print(f"  {number}")

print("斐波那契数列前10项:")
fib_gen = fibonacci_generator()
for i in range(10):
    print(f"  {next(fib_gen)}")
print()

# 10. 内置函数示例
print("10. 内置函数示例")
print("-" * 40)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 常用内置函数
print(f"最大值: {max(numbers)}")
print(f"最小值: {min(numbers)}")
print(f"总和: {sum(numbers)}")
print(f"长度: {len(numbers)}")
print(f"绝对值: {abs(-5)}")
print(f"四舍五入: {round(3.14159, 2)}")
print(f"类型: {type(numbers)}")

# zip函数
names = ["张三", "李四", "王五"]
scores = [85, 92, 78]
for name, score in zip(names, scores):
    print(f"  {name}: {score}分")

# enumerate函数
for index, name in enumerate(names, 1):
    print(f"  第{index}个: {name}")
print()

# 11. 函数文档和注释
print("11. 函数文档和注释")
print("-" * 40)

def calculate_circle_area(radius):
    """
    计算圆的面积
    
    参数:
        radius (float): 圆的半径
        
    返回:
        float: 圆的面积
    """
    import math
    return math.pi * radius ** 2

# 查看函数文档
print("函数文档:")
print(calculate_circle_area.__doc__)

# 使用函数
area = calculate_circle_area(5)
print(f"半径为5的圆面积: {area:.2f}")
print()

# 12. 总结
print("12. 函数重要概念总结")
print("-" * 40)
print("""
函数的核心概念：
1. 定义：使用 def 关键字定义函数
2. 参数：位置参数、关键字参数、默认参数、可变参数
3. 返回值：使用 return 语句返回值，可返回多个值（元组）
4. 作用域：局部变量和全局变量
5. 高阶函数：函数作为参数或返回值
6. Lambda函数：匿名函数，简洁的语法
7. 递归函数：函数调用自身
8. 装饰器：修改或增强函数功能
9. 生成器：使用 yield 返回迭代器

函数的好处：
- 代码重用
- 模块化
- 提高可读性
- 便于测试和维护

最佳实践：
- 函数名应该清晰描述功能
- 函数应该只做一件事
- 使用文档字符串说明函数用途
- 保持函数简短（通常不超过20行）
- 避免副作用，尽量使用纯函数
""")

print("\n=== 教程结束 ===")
