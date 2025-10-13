# Python 类教程

这个目录包含了Python面向对象编程的基础教程。

## 内容概述

- **类的基本概念**：类、对象、属性、方法
- **面向对象三大特性**：封装、继承、多态
- **特殊方法**：构造函数、字符串表示、运算符重载
- **装饰器**：@property、@classmethod、@staticmethod

## 文件说明

- `python_class_tutorial.py` - 完整的类教程示例代码
- `class_examples.py` - 额外的类使用示例

## 学习目标

完成本教程后，您将能够：

1. 理解类和对象的概念
2. 创建自定义类并实例化对象
3. 使用继承创建类层次结构
4. 实现封装来保护数据
5. 利用多态编写灵活的代码
6. 使用特殊方法和装饰器

## 运行示例

```bash
cd tutorials/class_tutorial
python python_class_tutorial.py
```

## 核心概念

### 1. 基本类定义
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def introduce(self):
        return f"我叫{self.name}，今年{self.age}岁"
```

### 2. 继承
```python
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
```

### 3. 封装
```python
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance  # 私有属性
    
    def get_balance(self):
        return self.__balance
```

### 4. 多态
```python
class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "汪汪！"
```

## 下一步

完成本教程后，可以继续学习：
- [函数教程](../function_tutorial/)
- [模块化编程教程](../module_tutorial/)
