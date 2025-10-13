# Python 函数教程

这个目录包含了Python函数编程的基础教程。

## 内容概述

- **函数基础**：定义、调用、参数、返回值
- **参数类型**：位置参数、关键字参数、默认参数、可变参数
- **作用域**：局部变量、全局变量、nonlocal关键字
- **高级函数**：高阶函数、lambda函数、递归函数
- **装饰器和生成器**：函数装饰器、生成器函数

## 文件说明

- `python_function_tutorial.py` - 完整的函数教程示例代码
- `function_examples.py` - 额外的函数使用示例

## 学习目标

完成本教程后，您将能够：

1. 理解函数的基本概念和作用
2. 定义和调用各种类型的函数
3. 使用不同的参数传递方式
4. 理解变量作用域和生命周期
5. 编写高阶函数和lambda函数
6. 实现递归函数解决复杂问题
7. 使用装饰器和生成器

## 运行示例

```bash
cd tutorials/function_tutorial
python python_function_tutorial.py
```

## 核心概念

### 1. 基本函数定义
```python
def greet(name):
    return f"你好，{name}！"

def add(a, b):
    return a + b
```

### 2. 参数类型
```python
# 位置参数
def describe(name, age, city):
    pass

# 关键字参数  
describe(name="张三", age=25, city="北京")

# 默认参数
def greet(name="朋友"):
    pass

# 可变参数
def sum_numbers(*args):
    return sum(args)
```

### 3. 返回值
```python
def calculate_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter  # 返回元组
```

### 4. Lambda函数
```python
square = lambda x: x ** 2
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
```

### 5. 装饰器
```python
def timer_decorator(func):
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"执行时间: {end-start:.2f}秒")
        return result
    return wrapper

@timer_decorator
def slow_function():
    time.sleep(1)
```

### 6. 生成器
```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

## 最佳实践

1. 函数应该只做一件事
2. 使用有意义的函数名
3. 保持函数简短（通常不超过20行）
4. 使用文档字符串说明函数用途
5. 避免副作用，尽量使用纯函数

## 下一步

完成本教程后，可以继续学习：
- [类教程](../class_tutorial/)
- [模块化编程教程](../module_tutorial/)
