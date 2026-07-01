import pandas as pd
import numpy as np

"""
df = pd.DataFrame(
    {
        "姓名": ["小明", "小红", "小刚"],
        "数学": [85, 92, 78],
        "英语": [90, 88, 95],
    }
)
print(df)
print(df["数学"], type(df["数学"]))
print("数学的平均分", df["数学"].mean())

# print("NaN", np.nan)
s = pd.Series([1, 2, np.nan, 4])
print(s)
print(s.isna())


scores = pd.Series([88, 92, 85, 96])
print(scores)
# 自定义标签
named = pd.Series([88, 92, 85], index=["张三", "李四", "王五"])
print(named)


# 创建 Series
sales = pd.Series([1200, 1500, 1800, 2100], index=["Q1", "Q2", "Q3", "Q4"])
print("Q2", sales["Q2"])
print("求和", sales.sum())
print("求均值 ", sales.mean())
print("统计摘要", sales.describe())


# 字典创建：每列长度必须相同
df = pd.DataFrame(
    {
        "产品": ["手机", "电脑", "平板"],
        "销量": [120, 85, 150],
        "单价": [2999, 5999, 2499],
    }
)
print(df)

# 示例数据
df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "年龄": [20, 21, 19, 22],
        "成绩": [85.5, 92.0, 78.5, 88.0],
    }
)
#  取前二行
print("head", df.head(2))
print("shape", df.shape)
print("info", df.info())
print("describe", df.describe())



df = pd.DataFrame(
    {
        "产品": ["手机", "电脑", "平板"],
        "销量": [120, 85, 150],
        "单价": [2999, 5999, 2499],
    }
)
# print("销量:", df["销量"], type(df["销量"]))

# print("产品单价:", df[["产品", "单价"]])
# 增加了销售额这一列
df["销量额"] = df["销量"] * df["单价"]
print(df)


df = pd.DataFrame(
    {"姓名": ["张三", "李四", "王五"], "年龄": [20, 21, 19], "成绩": [85.5, 92.0, 78.5]}
)
print(df)
print("第2行:\n", df.loc[1])
# 取第一行第一列那个单元格的值
print("单元格", df.loc[0, "姓名"])
# 取多行和多列
# 切片 df.loc[1:2, '姓名':'成绩'] 含结束标签
print("子表", df.loc[0:1, ["姓名", "成绩"]])



df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "年龄": [20, 21, 19, 22],
        "成绩": [85.5, 92.0, 78.5, 88.0],
    }
)
print(df)
# print("iloc第2行:", df.iloc[1])
# iloc 只用整数位置，切片不含结束位置
print("行切片", df.iloc[1:3])
#  行的位置传:表示所有的行
#  列的位置传:表示所有的列
#  列的位置传 1:3,指的是从索引为1到索引为3的列，不包括3
print("列切片", df.iloc[:, 1:3])


df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "成绩": [85.5, 92.0, 78.5, 88.0],
        "城市": ["北京", "上海", "广州", "深圳"],
    }
)
print(df)
print("high", df[df["成绩"] > 85])

print("成绩大于85并且城市不是上海", df[(df["成绩"] > 85) & (df["城市"] != "上海")])


df = pd.DataFrame({"姓名": ["张三", "李四", "王五"], "成绩": [85, 92, 78]})
print(df)
df["等级"] = ["良好", "优秀", "及格"]
print(df)
df.loc[df["成绩"] < 80, "等级"] = "待提升"
print(df)


df = pd.DataFrame(
    {"姓名": ["张三", "李四", "王五"], "年龄": [20, 21, 19], "备注": ["", "班长", ""]}
)
print(df)
print("-----")
df2 = df.drop(columns=["备注"])
print(df2)
print("-----")
df3 = df.drop(index=[0])
print(df3)

# df['成绩']  取的是成绩这一列的数据  为什么 df[df['成绩'] > 85] 就成取行了 没有太理解 是不是只要里面是布尔值 就是取行
df = pd.DataFrame({"姓名": ["张三", "李四", "王五"], "成绩": [85, 92, 78]})
print(df)
print(df["成绩"])
print(df[df["成绩"] > 85])

# 创建示例数据
df = pd.DataFrame(
    {
        "城市": ["北京", "上海", "广州"],
        "人口": [2154, 2487, 1868],
        "GDP": [36102, 38701, 25019],
    }
)
# df.to_csv("城市数据.csv", index=False, encoding="utf-8-sig")
# na_values 的意思是把--作为NaN的值
csv = pd.read_csv(
    "城市数据.csv",
    encoding="utf-8-sig",
    usecols=["城市", "人口"],
    na_values=["--"],
    nrows=1,
)
print(csv)
print("列表", df.columns.tolist())

# 创建数据
df = pd.DataFrame({"产品": ["手机", "电脑"], "销量": [120, 85]})
# df.to_excel("销量.xlsx", index=False, sheet_name="Q1")

loaded = pd.read_excel("销量.xlsx", sheet_name="Q1")
print(loaded)

# JSON 字符串（列表里每个对象是一行）

from io import StringIO

# orient="records"作用是指定JSON与DataFrame之间的转换格式
# records表示每行数据作为一个字典对象，整体为字典列表
df = pd.read_json(StringIO(json_str), orient="records")
print(df)
# 导出为json文件
df.to_json("用户列表.json", orient="records", force_ascii=False, indent=2)
"""
json_str = """
[
["张三",20,"北京"],
["李四",21,"上海"]
]

from io import StringIO

# orient="records"作用是指定JSON与DataFrame之间的转换格式
# records表示每行数据作为一个字典对象，整体为字典列表
# values的意思是纯数据，无列名，节约空间
df = pd.read_json(StringIO(json_str), orient="values")
print(df)


df = pd.DataFrame(
    {"姓名": ["张三", "李四"], "年龄": [35, 30], "城市": ["北京", "上海"]}
)
# 主要有两类 一类是列表数组类 一类是字典类
# records [{"A":1,"B",4},{"A":2,"B",5}]  最常用的API交互用的
# values [[1,4],[2,5]]   纯数据，无列名，节约空间
# index {"0":{"A":1,"B",4},"1":{"A":2,"B",5}} 需要保留行索引
# columns {"A":{"0":1,"1":2},"B":{"0":4,"1":5}} 按列存储的，数据导出的时候比较常用
# table {"schema":{},data:[]} 保留完整的元数据信息

df = pd.DataFrame({"A": [1, 4], "B": [2, 5]})
df.to_json("用户.json", orient="table", force_ascii=False, indent=2)

records
[
  {
    "A":1,
    "B":2
  },
  {
    "A":4,
    "B":5
  }
]
values
[
  [
    1,
    2
  ],
  [
    4,
    5
  ]
]
index
{
  "0":{
    "A":1,
    "B":2
  },
  "1":{
    "A":4,
    "B":5
  }
}
columns
{
  "A":{
    "0":1,
    "1":4
  },
  "B":{
    "0":2,
    "1":5
  }
}
table
{
  "schema":{
    "fields":[
      {
        "name":"index",
        "type":"integer"
      },
      {
        "name":"A",
        "type":"integer"
      },
      {
        "name":"B",
        "type":"integer"
      }
    ],
    "primaryKey":[
      "index"
    ],
    "pandas_version":"1.4.0"
  },
  "data":[
    {
      "index":0,
      "A":1,
      "B":2
    },
    {
      "index":1,
      "A":4,
      "B":5
    }
  ]
}



# 含缺失值的数据
df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "数学": [85, np.nan, 92, 78],
        "英语": [90, 88, np.nan, 95],
    }
)
# 统计每列缺失的数量
print("统计缺失:\n", df.isna().sum())
# 用列的均值去填充
df["数学"] = df["数学"].fillna(df["数学"].mean())
df["英语"] = df["英语"].fillna(df["英语"].mean())
print(df)




df = pd.DataFrame(
    {
        "订单号": ["A001", "A002", "A001", "A003"],
        "客户": ["张三", "李四", "张三", "王五"],
        "金额": [100, 200, 100, 150],
    }
)
print(df)
# 删除完全 重复的行
df_unique = df.drop_duplicates(subset=["订单号"])
print(df_unique)


df = pd.DataFrame(
    {
        "日期": ["2024-01-15", "2024/02/20", "2024-03-10"],
        "销售额": ["1200", "1500", "1800"],
    }
)
df["销售额"] = df["销售额"].astype(int)
print(df)
# 日期格式不统一的时候，可以用 format="mixed",让pandas逐条自动识别
df["日期"] = pd.to_datetime(df["日期"], format="mixed")
print(df.dtypes)
print(df)


df = pd.DataFrame(
    {
        "姓名": ["张三", "李四", "王五", "赵六"],
        "数学": [85, 92, 78, 96],
        "英语": [90, 87, 95, 82],
    }
)
sorted_df = df.sort_values(by="数学", ascending=False)
print(sorted_df)



df = pd.DataFrame(
    {
        "地区": ["华东", "华南", "华东", "华南", "华北"],
        "产品": ["A", "B", "A", "B", "A"],
        "销售额": [1000, 1500, 1200, 1800, 900],
    }
)
by_region = df.groupby("地区")["销售额"].sum()
print(by_region)

by_two = df.groupby(["地区", "产品"])["销售额"].sum()
print(by_two)


# 全年级的学生
# 班级A 男1 90
# 班级A 男2 90
# 班级B 男3 80
# 班级B 男4 80
# 班级A 女1 70
# 班级A 女2 60
# 班级B 女3 70
# 班级B 女4 60
# 分组汇总
# 统计班级A全班的分数总和90+90+70+60=
# 统计班级A男生的总分90+90=180


df1 = pd.DataFrame({"姓名": ["张三", "李四"], "年龄": [20, 21]})
print(df1)
df2 = pd.DataFrame({"姓名": ["张三", "李四"], "年龄": [20, 21]})
print(df2)
# 纵向拼接 行增加了
merged = pd.concat([df1, df2], ignore_index=True)
print(merged)
# 横向拼接 列增加了
merged2 = pd.concat([df1, df2], ignore_index=True, axis=1)
print(merged2)

# axis 指定操作的方向
# axis=0 默认值，纵向 行方向
# axis=1 横向 列方向
# axis=0向下走加行，axis =1向右走加列
# 宽表就是列多行少的列，每行是一个主体，每列表示一个属性或者说指标

"""

orders = pd.DataFrame(
    {
        "订单号": ["O1", "O2", "O3"],
        "客户ID": ["C1", "C2", "C1"],
        "金额": [100, 200, 150],
    }
)
print(orders)
customers = pd.DataFrame(
    {"客户ID": ["C1", "C2", "C4"], "客户名": ["张三", "李四", "王五"]}
)
print(customers)
result = pd.merge(orders, customers, on="客户ID", how="outer")
print(result)
