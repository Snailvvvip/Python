# API

- 配置数据库	app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://..."
- 初始化	db = SQLAlchemy(app) 或 db.init_app(app)
- 建表	with app.app_context(): db.create_all()
- 定义模型	class User(db.Model): ...
- 查询	db.session.scalars(db.select(User).where(...)).all()
- 按主键	db.session.get(User, 1) 或 db.get_or_404(User, 1)
- 插入	db.session.add(obj); db.session.commit()
- 删除	db.session.delete(obj); db.session.commit()
- 分页	db.paginate(db.select(User))

- 建引擎	create_engine("mysql+pymysql://user:pass@host:3306/db?charset=utf8mb4")
- 建表	Base.metadata.create_all(engine)
- 开会话	with Session(engine) as session:
- 自动提交	with session.begin(): 或 SessionFactory.begin()
- 插入	session.add(obj) / add_all([...])
- 查询	session.scalars(select(Model).where(...)).all()
- 按主键	session.get(Model, pk)
- 更新	改属性 + commit()，或 update(Model).where(...).values(...)
- 删除	session.delete(obj)，或 delete(Model).where(...)
- 预加载	.options(selectinload(Model.relation))
- 异步引擎	create_async_engine("mysql+aiomysql://user:pass@host:3306/db?charset=utf8mb4")
- 异步查询	await session.scalars(select(Model))


# execute 与 scalars 区别
-  execute直接 返回Result对象，每行是一个元组 比如 [(1,张三),(2,李四)]
- scalars 返回的是ScalarResult,每行是单个值  [1,2],[张三，李四]

- session.scalars(select(User)) 推荐用于查单表 ORM 实体，直接得到对象，无需解包。
- session.execute(select(User)) 返回 Row，需 row[0] 取 ORM 实例。
- 多列/聚合必须用 execute，返回 Row 或标量结果。


session.execute
(<User(id=1,name=张三,age=25,city=北京)>,) <class 'sqlalchemy.engine.row.Row'>


session.scalars
<User(id=1,name=张三,age=25,city=北京)> <class '__main__.User'>

# scalar & scalars
- scalar 标量，即单个数值/单一值(用于区分数组，向量，元组) 
- scalars 是scalar的复数，表示多个标量值  
核心作用就是从查询结果中提取第一列的值，返回标量值列表，而不是完整的行对象

# execute设计为通用的SQl执行接口，需要支持各种查询场景，返回统一的格式，所以默认用行(Row)对象包装，即使你只有一列
# 为什么要元组或者说用行对象来包装
# 1. 支持多列查询 result = session.execute(select(User.id,User.name))
# 2.保持接口的一致性 不管是单列还是多列，返回都是行对象

# session.excute(select(User.id)) 结果 [(1,),(2,),(3,)]
# session.excute(select(User.id)).scalas()  结果就会去掉元组的包装,直接取值 [1,2,3]

execute   [(User(1,zs),),(User(1,zs),)]

scalars  [User(1,zs), User(2,zs)]

# 不是拆开了，是取第一元素


# UPDATE users SET age=%(age)s WHERE users.age > %(age_1)s
# {'age': 30, 'age_1': 10}

# 这是Python字符串格式化的占位符语法，用于在SQL中安全的传递参数
# % 表示这是一个占位符 (age)参数名 会从字典中取key为age的值   s类型标识符 s=string 会被 转成字符串

# 好像还有一个不带s的 scalar 
# scalar()       scalars()
# scalar() 返回单个值 标量类型比如 1  张三 ，用来查询聚合或单行单列
# scalars() 多个值的列表 list类型 查询多行单列
# scalars().first() 取第一1个值  取第一个结果



CREATE TABLE users (
        id INTEGER NOT NULL AUTO_INCREMENT,
        name VARCHAR(50) NOT NULL,
        age INTEGER NOT NULL,
        PRIMARY KEY (id)
)

CREATE TABLE addresses (
        id INTEGER NOT NULL AUTO_INCREMENT,
        email VARCHAR(100) NOT NULL,
        user_id INTEGER NOT NULL,
        PRIMARY KEY (id),
        FOREIGN KEY(user_id) REFERENCES users (id)
)
 INSERT INTO users (name, age) VALUES (%(name)s, %(age)s)
{'name': '赵六', 'age': 35}

INSERT INTO addresses (email, user_id) VALUES (%(email)s, %(user_id)s)
{'email': 'zhaoliu1@qq.com', 'user_id': 1}
 INSERT INTO addresses (email, user_id) VALUES (%(email)s, %(user_id)s)
 {'email': 'zhaoliu2@qq.com', 'user_id': 1}



INSERT INTO courses (title) VALUES (%(title)s)
{'title': '语文'}
INSERT INTO courses (title) VALUES (%(title)s)
{'title': '数学'}
INSERT INTO courses (title) VALUES (%(title)s)
 {'title': '英语'}
INSERT INTO students (name) VALUES (%(name)s)
 {'name': '张三'}
INSERT INTO students (name) VALUES (%(name)s)
{'name': '李四'}
INSERT INTO student_course (student_id, course_id) VALUES (%(student_id)s, %(course_id)s)
[{'student_id': 1, 'course_id': 1},
{'student_id': 1, 'course_id': 2},
{'student_id': 2, 'course_id': 2},
{'student_id': 2, 'course_id': 3}]


 SELECT users.id, users.name, users.age, users.city
FROM users
WHERE users.age > %(age_1)s AND users.city = %(city_1)s

 SELECT users.id, users.name, users.age, users.city
FROM users
WHERE users.age > %(age_1)s OR users.city = %(city_1)s

 SELECT users.id, users.name, users.age, users.city
FROM users
WHERE users.name LIKE %(name_1)s

SELECT users.id, users.name, users.age, users.city
FROM users
WHERE users.city IN (%(city_1_1)s, %(city_1_2)s)

SELECT users.id, users.name, users.age, users.city
FROM users
WHERE users.age BETWEEN %(age_1)s AND %(age_2)s

# selectinload & joinedload
- 列表页批量展示 一对多 / 多对多 集合：优先 selectinload
- 详情页只需 多对一 父对象：joinedload 往往更直接


# SQLAlchemy & SQL关键字
select where order_by 等方法 本质上就是将SQL语句抽象为python对象，并生成对应的SQL字符串
# SQLAlchemy     SQL关键字       说明
select(表)     select from 表     查询某个列
.where(条件)    WHERE 条件         过滤
.order_by(字体) ORDER BY字段       排序
.group_by(字段)  GROUP BY 字段     分组
.having(条件)    HAVING条件       分组后的过滤
.limit(条数)     LIMIT 条数      限制返回的行数
.offset(n)      OFFSET n        跳过的行数
.join(表)       JOIN 表         表连接
.distinct()     DISTINCT       去重


# 注意SQL语句它是有顺序要求，不能随便写
# select(User).limit(10).where(User.age >18)
# select(User).where(User.age >18).limit(10)


SELECT users.name
FROM users
WHERE users.age >18
GROUP BY users.`name`
HAVING COUNT(users.id)==1
ORDER BY users.`name`
LIMIT 10
OFFSET 10

stmt = (
  select(User.name)
  .join()
  .where()
  .group_by()
  .having()
  .order_by()
  .limit()
  .offset()
)
# sqlalchemy   聚合函数 忽略null吗    mysql是忽略的  除非是  count
# 忽略不忽略 取决于数据库，sqlalchemy并不改变数据库的聚合逻辑
# 完全 取决于你用的哪个数据库



# 这种预加载策略是二次查询
# 第一次是查询所有的用户，得到所有的用户ID
SELECT users.id, users.name FROM users
# 第二次用这些用户的ID作为范围一次性查询这些用户ID对应的所有的地址
SELECT addresses.user_id AS addresses_user_id, addresses.id AS addresses_id, addresses.email AS addresses_email
FROM addresses
WHERE addresses.user_id IN (1, 2)