"""
s1 = "双引号"
s2 = "单引号"
s3 = "这里可以写多行文本"


print(len(s3))
print(type(s1))
s4 = '\n\t"'



text = "hello python"
print(text[0])
print(text[-1])
print(text[0:5])
print(text[6:])


email = "   USER@example.com  "

print(email.strip().lower())




url = "http://api.example.com/users"
print(url.startswith("http"))
print(url.endswith("users"))

msg = "操作成功"
print("成功" in msg)

text = "hello world"
print(text.find("world"))
print(text.replace("world", "python"))
"""

csv = "apple,banana,orange"
fruits = csv.split(",")
print(fruits)
joined_fruits = ",".join(fruits)
print(joined_fruits)
