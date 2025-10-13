# Python 模块化编程教程

这个目录包含了Python模块和包的使用教程。

## 内容概述

- **模块基础**：创建、导入、使用模块
- **导入方式**：多种导入语法和最佳实践
- **包结构**：创建和组织Python包
- **模块搜索路径**：理解Python如何查找模块
- **相对导入**：在包内使用相对导入

## 文件说明

- `my_utils.py` - 示例工具模块
- `main_program.py` - 模块导入演示
- `package_demo.py` - 包使用演示
- `my_package/` - 示例Python包
  - `__init__.py` - 包初始化文件
  - `math_utils.py` - 数学工具模块
  - `string_utils.py` - 字符串处理模块
  - `file_utils.py` - 文件操作模块

## 学习目标

完成本教程后，您将能够：

1. 理解模块和包的概念
2. 创建可重用的Python模块
3. 使用不同的导入方式
4. 组织代码到包结构中
5. 理解模块搜索机制
6. 编写可维护的模块化代码

## 运行示例

```bash
cd tutorials/module_tutorial

# 测试模块导入
python main_program.py

# 测试包导入
python package_demo.py

# 测试模块独立运行
python my_utils.py
```

## 核心概念

### 1. 模块创建
```python
# my_utils.py
"""一个实用的工具模块"""

VERSION = "1.0.0"

def greet(name):
    return f"你好，{name}！"

if __name__ == "__main__":
    # 模块测试代码
    print(greet("测试用户"))
```

### 2. 导入方式
```python
# 导入整个模块
import my_utils
print(my_utils.greet("张三"))

# 导入特定函数
from my_utils import greet
print(greet("李四"))

# 导入所有内容（不推荐）
from my_utils import *

# 给模块起别名
import my_utils as utils
```

### 3. 包结构
```
my_package/
├── __init__.py      # 包初始化文件
├── math_utils.py    # 数学工具模块
├── string_utils.py  # 字符串处理模块
└── file_utils.py    # 文件操作模块
```

### 4. 包导入
```python
# 导入整个包
import my_package

# 从包中导入模块
from my_package import math_utils

# 从包模块中导入函数
from my_package.math_utils import add
```

### 5. 包初始化文件
```python
# __init__.py
"""my_package - 示例Python包"""

__version__ = "1.0.0"

# 在包级别导入常用功能
from .math_utils import add, multiply
from .string_utils import reverse_string

# 定义包的公开接口
__all__ = ['add', 'multiply', 'reverse_string']
```

## 最佳实践

1. 使用有意义的模块名
2. 在模块中使用文档字符串
3. 使用 `if __name__ == "__main__":` 进行模块测试
4. 避免循环导入
5. 在包中使用相对导入
6. 使用 `__all__` 控制包的公开接口

## 模块搜索路径

Python按以下顺序查找模块：
1. 当前目录
2. PYTHONPATH环境变量指定的目录
3. Python安装目录的标准库位置

## 下一步

完成本教程后，可以继续学习：
- [类教程](../class_tutorial/)
- [函数教程](../function_tutorial/)
