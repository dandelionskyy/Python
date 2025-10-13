"""
string_utils - 字符串工具模块

提供常用的字符串处理函数。
"""

def reverse_string(s):
    """反转字符串"""
    return s[::-1]

def count_words(text):
    """统计文本中的单词数量"""
    words = text.split()
    return len(words)

def is_palindrome(s):
    """判断是否为回文字符串"""
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def capitalize_words(text):
    """将每个单词的首字母大写"""
    return ' '.join(word.capitalize() for word in text.split())

def remove_whitespace(text):
    """移除所有空白字符"""
    return ''.join(text.split())

if __name__ == "__main__":
    # 模块测试代码
    print("string_utils模块测试:")
    test_string = "hello world"
    print(f"原字符串: {test_string}")
    print(f"反转后: {reverse_string(test_string)}")
    print(f"单词数量: {count_words(test_string)}")
    print(f"是回文吗? {is_palindrome('racecar')}")
