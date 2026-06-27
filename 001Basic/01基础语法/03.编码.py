"""
s = "Hello 世界"
# str -> bytes
b = s.encode("utf-8")
print(b)
# bytes-str
print(b.decode("utf-8"))


text = "你好"
print(text.encode("utf-8"))
print(len("A".encode("utf-8")))
print(len("你".encode("utf-8")))
"""

with open("data.txt", "w", encoding="utf-8") as f:
    f.write("你好")

with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)
