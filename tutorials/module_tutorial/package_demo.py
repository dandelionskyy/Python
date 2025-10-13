"""
package_demo - 演示如何使用Python包

这个文件展示了如何导入和使用我们创建的my_package包。
"""

print("=== Python包使用演示 ===\n")

# 方式1：导入整个包
print("1. 导入整个包")
print("-" * 40)
import my_package

print(f"包版本: {my_package.__version__}")
print(f"包作者: {my_package.__author__}")

# 使用包中导出的函数
print(f"5 + 3 = {my_package.add(5, 3)}")
print(f"4 × 6 = {my_package.multiply(4, 6)}")
print(f"5的阶乘 = {my_package.factorial(5)}")
print(f"反转字符串: {my_package.reverse_string('hello')}")
print()

# 方式2：从包中导入特定模块
print("2. 从包中导入特定模块")
print("-" * 40)
from my_package import math_utils, string_utils

# 使用模块中的函数
print(f"10 - 4 = {math_utils.subtract(10, 4)}")
print(f"15 ÷ 3 = {math_utils.divide(15, 3)}")
print(f"7是奇数吗? {math_utils.is_odd(7)}")

test_text = "python programming is fun"
print(f"原文本: {test_text}")
print(f"单词数量: {string_utils.count_words(test_text)}")
print(f"首字母大写: {string_utils.capitalize_words(test_text)}")
print(f"是回文吗? 'madam' -> {string_utils.is_palindrome('madam')}")
print()

# 方式3：从包模块中导入特定函数
print("3. 从包模块中导入特定函数")
print("-" * 40)
from my_package.file_utils import file_exists, create_directory

# 使用导入的函数
test_dir = "test_directory"
create_directory(test_dir)
print(f"目录 '{test_dir}' 已创建")
print(f"目录存在吗? {file_exists(test_dir)}")

# 清理测试目录
import shutil
if file_exists(test_dir):
    shutil.rmtree(test_dir)
    print(f"测试目录 '{test_dir}' 已删除")
print()

# 方式4：使用包的子模块
print("4. 使用包的子模块")
print("-" * 40)
import my_package.math_utils as math_tools
import my_package.string_utils as str_tools

# 使用别名访问模块功能
print("数学运算:")
print(f"2 + 3 × 4 = {math_tools.add(2, math_tools.multiply(3, 4))}")
print(f"10是偶数吗? {math_tools.is_even(10)}")

print("\n字符串操作:")
sentence = "the quick brown fox"
print(f"原句: {sentence}")
print(f"移除空白: '{str_tools.remove_whitespace(sentence)}'")
print(f"反转: {str_tools.reverse_string(sentence)}")
print()

# 方式5：包的综合应用
print("5. 包的综合应用示例")
print("-" * 40)

def demonstrate_package():
    """演示包的综合使用"""
    
    # 创建测试文件
    test_file = "demo_data.txt"
    content = """Python是一种强大的编程语言
它简单易学，功能强大
广泛应用于Web开发、数据分析、人工智能等领域"""
    
    # 使用包中的文件工具
    my_package.write_file(test_file, content)
    print(f"已创建测试文件: {test_file}")
    
    # 读取并处理文件内容
    file_content = my_package.read_file(test_file)
    print(f"文件内容:\n{file_content}")
    
    # 使用字符串工具分析内容
    word_count = my_package.count_words(file_content)
    line_count = len(file_content.split('\n'))
    print(f"文件统计: {line_count} 行, {word_count} 个单词")
    
    # 使用数学工具
    print(f"行数的阶乘: {my_package.factorial(line_count)}")
    
    # 清理测试文件
    import os
    if os.path.exists(test_file):
        os.remove(test_file)
        print(f"测试文件 '{test_file}' 已删除")

# 运行演示
demonstrate_package()

print("\n=== 包结构信息 ===")
print("包包含的模块:")
print("- math_utils: 数学工具函数")
print("- string_utils: 字符串处理函数") 
print("- file_utils: 文件操作函数")
print("- __init__.py: 包初始化文件")

print("\n=== 演示结束 ===")
