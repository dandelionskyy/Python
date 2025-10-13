"""
file_utils - 文件工具模块

提供常用的文件操作函数。
"""

import os

def read_file(filename):
    """读取文件内容"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"文件 '{filename}' 不存在")
    except Exception as e:
        raise Exception(f"读取文件时出错: {e}")

def write_file(filename, content):
    """写入内容到文件"""
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        return True
    except Exception as e:
        raise Exception(f"写入文件时出错: {e}")

def file_exists(filename):
    """检查文件是否存在"""
    return os.path.exists(filename)

def get_file_size(filename):
    """获取文件大小（字节）"""
    if file_exists(filename):
        return os.path.getsize(filename)
    else:
        raise FileNotFoundError(f"文件 '{filename}' 不存在")

def create_directory(dirname):
    """创建目录"""
    try:
        os.makedirs(dirname, exist_ok=True)
        return True
    except Exception as e:
        raise Exception(f"创建目录时出错: {e}")

if __name__ == "__main__":
    # 模块测试代码
    print("file_utils模块测试:")
    test_filename = "test_file.txt"
    
    # 测试写入文件
    write_file(test_filename, "这是一个测试文件\nHello World!")
    print(f"文件 '{test_filename}' 已创建")
    
    # 测试读取文件
    content = read_file(test_filename)
    print(f"文件内容: {content}")
    
    # 测试文件信息
    print(f"文件存在吗? {file_exists(test_filename)}")
    print(f"文件大小: {get_file_size(test_filename)} 字节")
    
    # 清理测试文件
    if file_exists(test_filename):
        os.remove(test_filename)
        print(f"测试文件 '{test_filename}' 已删除")
