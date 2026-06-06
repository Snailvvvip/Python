"""
char = "中"

print(ord(char))  # 获得中这个汉字对应的码点,也就是这个汉字对应的身份证号 20013
print(f"U+{ord(char):04X}")  # U+ 4E2D
print(char.encode("utf-8"))
print(char.encode("utf-8").hex())
"""

# 下面可以实现字符和码点互相转换
print(ord("中"))
print(chr(0x4E2D))


# 字符和字节序列
b = "你好".encode("utf-8")
print(b.decode("utf-8"))
