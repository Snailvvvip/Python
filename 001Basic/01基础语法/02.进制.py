"""
dec_num = 100
bin_num = 0b1100100
hex_num = 0x64
print(dec_num, bin_num, hex_num)
"""

num = 255
print(bin(num))  # 10进制转2进制
print(hex(num))  # 10进制转16进制
# 把其它进制的字符串转成10进制的数
print(int("ff", 16))
print(int("0xFF", 16))
print(int("11111111", 2))

# 如果需要输出无前缀的十六进制
num = 42
print(f"{num:x}")  # 转成十六进制,字母用小写
print(hex(num)[2:])  # 2a
print(f"{num:X}")  # 转成十六进制,字母用大写
print(f"{num:b}")  # 转成二进制

# 解析颜色值
# #FF0000   slice(1,3)
red_hex = "#FF0000"
red = int(red_hex[1:3], 16)
green = int(red_hex[3:5], 16)
blue = int(red_hex[5:7], 16)
print(f"RGB:({red},{green},{blue})")
