"""
with open("access.log", "r", encoding="utf-8") as f:
    print(f.read())



with open("access.log", "a", encoding="utf-8") as f:
    f.write("\n第五行日志\n")

with open("access.log", "r", encoding="utf-8") as f:
    for line in f:
        print(line, end="")


lines = ["row1\n", "row2\n"]
with open("report.txt", "w", encoding="utf-8") as f:
    f.write("标题\n")
    for line in lines:
        f.write(line)

with open("report.txt", "w", encoding="utf-8") as f:
    f.write("标题\n")
    f.writelines(lines)


f = open("data.txt");
f.read()
f.close()


from pathlib import Path

text = Path("config.json").read_text("utf-8")
print(text)

Path("out.txt").write_text("hello\n", encoding="utf-8")


import json

data = {"name": "张三", "roles": ["admin"]}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("data.json", "r", encoding="utf-8") as f:
    # 从JSON对象读回Python字典
    data = json.load(f)
    print(data)

# json.dumps json.loads
"""

import csv

with open("users.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["张三", "25"])

with open("users.csv", "r", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        print(row)
# window \   mac /
path = "a\b\c"
