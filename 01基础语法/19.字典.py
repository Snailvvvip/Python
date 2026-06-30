"""
user = {"id": 1, "name": "Alice", "active": True}


empty = {}
person = {"name": "Bob", "age": 25}
# 直接访问字典的属性对应的值，如果这个key不存在的话会报错
print(person["name"], person["age"])
# get更安全，键不存在的时候返回None
print(person.get("city"))
# get可以设置默认值，键不存在的时候返回默认值
print(person.get("city", "默认北京"))

person = {"name": "Bob", "age": 25}
# 修改已经存在的键的值
person["age"] = 26
# 添加不存在的键值对
person["city"] = "北京"
# 批量更新多个键
person.update({"age": 30, "salary": 10000})
print(person)
person2 = {"job": "hr"}
# 合并两个字典
print(person | person2)
# 删除指定的键
del person["city"]
# 删除键并返回对应的值，无键时会返回None
role = person.pop("job", None)
print(role)


person = {"name": "Bob", "age": 25}
print(person["name"])


def get(self, key, default=None):
    if key in self:
        return self[key]
    else:
        return default


print(get(person, "city", "默认北京"))



person = {"name": "Bob", "age": 25}
# 遍历key value
for key, value in person.items():
    print(key, value)
# 只遍历key
for key in person:
    print(key)
for key in person.keys():
    print(key)
for value in person.values():
    print(value)
if "name" in person:
    print("有name字段")


# 实现安全累加计数
word_count = {}
for word in ["apple", "banana", "apple"]:
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)

# 嵌套字典
response = {"code": 200, "data": {"user_id": 1, "name": "Alice"}}
print(response["data"]["name"])

# 列表转字典
users = [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}]
user_by_id = {u["id"]: u for u in users}
print(user_by_id)
print(user_by_id[2]["name"])


# JSON和字典相互转换
import json

d = {"name": "Bob", "age": 20}
s = json.dumps(d)
print(s, type(s))
d2 = json.loads(s)
print(d2, type(d2))









d1 = {"a": 1, "b": [2, 3]}
d2 = copy.deepcopy(d1)
d2["b"].append(4)
print(d1)
print(d2)
"""

import copy

# dict.copy 字典对象的方法 仅限字典使用 不需要导入模块 更快一点
# copy.copy copy模块的方法 适用任何的python对象 实现在的通用的浅拷贝机制 需要导入copy模块 更慢一点
d1 = {"a": 1, "b": [2, 3]}
d2 = d1.copy()
d3 = copy.copy(d1)
d2["b"].append(4)
print(d1)
print(d2)
