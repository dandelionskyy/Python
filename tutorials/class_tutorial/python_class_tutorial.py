"""
Python 类(Class)教学教程

类(Class)是面向对象编程(OOP)的核心概念，它允许我们创建自定义的数据类型。
"""

print("=== Python 类(Class)基础教程 ===\n")

# 1. 基本类定义
print("1. 基本类定义")
print("-" * 40)

class Person:
    """这是一个Person类的示例"""
    
    # 类属性 - 所有实例共享
    species = "人类"
    
    # 初始化方法 (构造函数)
    def __init__(self, name, age):
        # 实例属性 - 每个实例独有
        self.name = name
        self.age = age
    
    # 实例方法
    def introduce(self):
        return f"大家好，我叫{self.name}，今年{self.age}岁。"
    
    def celebrate_birthday(self):
        self.age += 1
        return f"生日快乐！现在{self.name} {self.age}岁了。"

# 创建类的实例
person1 = Person("张三", 25)
person2 = Person("李四", 30)

print(person1.introduce())
print(person2.introduce())
print(f"物种: {Person.species}")
print()

# 2. 继承
print("2. 继承")
print("-" * 40)

class Student(Person):  # Student类继承自Person类
    def __init__(self, name, age, student_id, major):
        # 调用父类的初始化方法
        super().__init__(name, age)
        self.student_id = student_id
        self.major = major
    
    # 重写父类方法
    def introduce(self):
        return f"我是学生{self.name}，学号{self.student_id}，专业是{self.major}。"
    
    # 子类特有的方法
    def study(self, subject):
        return f"{self.name}正在学习{subject}。"

# 创建Student实例
student = Student("王五", 20, "2023001", "计算机科学")
print(student.introduce())
print(student.study("Python编程"))
print(f"物种: {Student.species}")  # 继承的类属性
print()

# 3. 封装
print("3. 封装")
print("-" * 40)

class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.__balance = initial_balance  # 私有属性（双下划线开头）
    
    # 公共方法访问私有属性
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"存款成功！当前余额: {self.__balance}"
        return "存款金额必须大于0"
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return f"取款成功！当前余额: {self.__balance}"
        return "余额不足或金额无效"
    
    def get_balance(self):
        return f"当前余额: {self.__balance}"
    
    # 使用@property装饰器创建只读属性
    @property
    def balance(self):
        return self.__balance

# 使用BankAccount类
account = BankAccount("赵六", 1000)
print(account.deposit(500))
print(account.withdraw(200))
print(account.get_balance())
# print(account.__balance)  # 这会报错，因为__balance是私有属性
print(f"通过属性访问余额: {account.balance}")
print()

# 4. 多态
print("4. 多态")
print("-" * 40)

class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "汪汪！"

class Cat(Animal):
    def speak(self):
        return "喵喵！"

class Duck(Animal):
    def speak(self):
        return "嘎嘎！"

# 多态示例
animals = [Dog(), Cat(), Duck()]

for animal in animals:
    print(f"动物说: {animal.speak()}")

print()

# 5. 静态方法和类方法
print("5. 静态方法和类方法")
print("-" * 40)

class MathUtils:
    PI = 3.14159
    
    @staticmethod
    def add(a, b):
        """静态方法 - 不需要访问类或实例"""
        return a + b
    
    @classmethod
    def get_pi(cls):
        """类方法 - 可以访问类属性"""
        return cls.PI
    
    @classmethod
    def create_circle(cls, radius):
        """类方法作为替代构造函数"""
        return Circle(radius)

class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return MathUtils.PI * self.radius ** 2

# 使用静态方法和类方法
print(f"静态方法计算: 5 + 3 = {MathUtils.add(5, 3)}")
print(f"类方法获取PI值: {MathUtils.get_pi()}")

circle = MathUtils.create_circle(5)
print(f"半径为5的圆面积: {circle.area():.2f}")
print()

# 6. 特殊方法（魔术方法）
print("6. 特殊方法（魔术方法）")
print("-" * 40)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __len__(self):
        return 2  # 二维向量
    
    def magnitude(self):
        return (self.x**2 + self.y**2)**0.5

v1 = Vector(3, 4)
v2 = Vector(1, 2)
v3 = v1 + v2

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v3}")
print(f"v1的模长: {v1.magnitude():.2f}")
print(f"v1的长度: {len(v1)}")
print(f"v1 == v2? {v1 == v2}")
print()

# 7. 总结
print("7. 类的重要概念总结")
print("-" * 40)
print("""
类(Class)的核心概念：
1. 封装(Encapsulation) - 隐藏内部实现细节
2. 继承(Inheritance) - 子类继承父类的属性和方法
3. 多态(Polymorphism) - 不同对象对同一方法有不同的实现

类的组成部分：
- 类属性：所有实例共享
- 实例属性：每个实例独有
- 方法：实例方法、类方法、静态方法
- 特殊方法：__init__, __str__, __add__ 等

访问控制：
- 公共属性：正常命名
- 私有属性：双下划线开头 (如 __balance)
- 保护属性：单下划线开头 (约定俗成)

装饰器：
- @property: 将方法转换为属性
- @classmethod: 类方法
- @staticmethod: 静态方法
""")

print("\n=== 教程结束 ===")
