"""
my_package - 一个示例Python包

这个包包含多个模块，演示了Python包的组织结构。
"""

__version__ = "1.0.0"
__author__ = "dandelion"

# 在包级别导入一些常用功能，方便用户使用
from .math_utils import add, multiply, factorial
from .string_utils import reverse_string, count_words
from .file_utils import read_file, write_file

# 定义包的公开接口
__all__ = [
    'add',
    'multiply', 
    'factorial',
    'reverse_string',
    'count_words',
    'read_file',
    'write_file'
]

print(f"my_package {__version__} 已加载")
