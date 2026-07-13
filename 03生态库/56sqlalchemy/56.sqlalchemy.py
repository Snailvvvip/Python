from sqlalchemy import (
    create_engine,
    Integer,
    String,
    Column,
    DateTime,
    TIMESTAMP,
    select,
    desc,
    update,
    delete,
    ForeignKey,
    Table,
    and_,
    or_,
)
from datetime import datetime
from sqlalchemy.orm import (
    DeclarativeBase,
    Session,
    Mapped,
    mapped_column,
    relationship,
    selectinload,
    joinedload,
)
from sqlalchemy.sql import func

# 定义MYSQL连接URL charset=utf8mb4支持中文和emoji
DATABASE_URL = "mysql+pymysql://root:root@127.0.0.1:3306/aidb?charset=utf8mb4"
# 创建引擎 echo=True表示会打印SQL pool_pre_ping=True表示在连接前检测连接可用性，避免MYSQL空闲断连后报错
engine = create_engine(DATABASE_URL, echo=True, pool_pre_ping=True)


# 声明ORM声明式基类
class Base(DeclarativeBase):
    pass


# 定义 User 模型，继承 Base
class User(Base):
    # 指定映射的数据库表名
    __tablename__ = "users"
    # 主键列
    id: Mapped[int] = mapped_column(primary_key=True)
    # 列字段定义
    name: Mapped[str] = mapped_column(String(50))
    # 字段定义：addresses: Mapped[list["Address"]] = relationship(
    addresses: Mapped[list["Address"]] = relationship(
        # 执行："Address", back_populates="user", cascade="all, delete-orphan"
        "Address",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # 定义对象的字符串表示，便于调试输出
    def __repr__(self):
        # 返回格式化字符串
        return f"<User(id={self.id}, name='{self.name}')>"


# 定义 Address 模型，继承 Base
class Address(Base):
    # 指定映射的数据库表名
    __tablename__ = "addresses"
    # 主键列
    id: Mapped[int] = mapped_column(primary_key=True)
    # 外键列
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    # 列字段定义
    email: Mapped[str] = mapped_column(String(100))
    # 字段定义：user: Mapped[User] = relationship("User", back_populates="addresses")
    user: Mapped[User] = relationship("User", back_populates="addresses")

    # 定义对象的字符串表示，便于调试输出
    def __repr__(self):
        # 返回格式化字符串
        return f"<Address(id={self.id}, email='{self.email}')>"


Base.metadata.create_all(engine)
# 使用上下文管理器开启 Session
with Session(engine) as session:
    addresses = session.scalars(select(Address).options(joinedload(Address.user))).all()
    for address in addresses:
        print(address.email, address.user.name)

"""

    # -------------------------------------- joinedload预加载 --------------------------------------------
    users = (
        # 使用joinedload也就是表连接预加载addresses
        session.execute(select(User).options(joinedload(User.addresses)))
        .unique()  # 去除重复结果
        .scalars()  # 只取标量结果
        .all()  # 取所有的结果
    )
    for user in users:
        for address in user.addresses:
            print(address.email)
   SELECT users.id, users.name, addresses_1.id AS id_1, addresses_1.user_id, addresses_1.email FROM users LEFT OUTER JOIN addresses AS addresses_1 ON users.id = addresses_1.user_id         
    
    # -------------------------------------- N+1 --------------------------------------------
    # select * from users 1 2 3
    #   select * from addresses where user_id = 1
    #   select * from addresses where user_id = 2
    #   select * from addresses where user_id = 3
    # user = session.scalars(select(User)).first()
    # for address in user.addresses:
    #    print(address.email)
    
    # selectinload :预加载addresses ，循环时不再额外查询
    # selectinload的意思 指定预加载策略，用于一次性加载关联数据，避免N+1查询问题
    users = session.scalars(select(User).options(selectinload(User.addresses))).all()
    for user in users:
        for address in user.addresses:
            print(address.email)

            # 这种预加载策略是二次查询
# 第一次是查询所有的用户，得到所有的用户ID
SELECT users.id, users.name FROM users
# 第二次用这些用户的ID作为范围一次性查询这些用户ID对应的所有的地址
SELECT addresses.user_id AS addresses_user_id, addresses.id AS addresses_id, addresses.email AS addresses_email
FROM addresses
WHERE addresses.user_id IN (1, 2)

# ------------------------------------ 复杂条件与聚合 ----------------------------------
# 定义 User 模型，继承 Base
class User(Base):
    # 指定映射的数据库表名
    __tablename__ = "users"
    # id字段，主键，自增长
    # 主键列
    id: Mapped[int] = mapped_column(primary_key=True, comment="主键")
    # name字段，最大长度50
    # 列字段定义
    name: Mapped[str] = mapped_column(String(50), unique=True, comment="用户名")
    # age字段
    # 年龄字段，整型
    age: Mapped[int]
    # city字段，最大长度50
    # 列字段定义
    city: Mapped[str] = mapped_column(String(50))

    # 定义对象的字符串表示，便于调试输出
    def __repr__(self):
        # 返回格式化字符串
        return f"<User(id={self.id}, name='{self.name}', age={self.age}, city='{self.city}')>"


Base.metadata.create_all(engine)
with Session(engine) as session:
    city_stats = session.execute(
        select(
            User.city,
            func.count(User.id).label("count"),
            func.avg(User.age).label(" "),
        ).group_by(User.city)
    ).all()
    for city, count, avg_age in city_stats:
        print(f"{city}:{count}人,平均年龄:{avg_age}")
    avg_age = session.execute(select(func.avg(User.age))).scalar_one()
    print("avg_age", avg_age)
    max_age = session.execute(select(func.max(User.age))).scalar_one()
    print("max_age", max_age)
    min_age = session.execute(select(func.min(User.age))).scalar_one()
    print("min_age", min_age)
    sum_age = session.execute(select(func.sum(User.age))).scalar_one()
    print("sum_age", sum_age)
    count_age = session.execute(select(func.count(User.age))).scalar_one()
    print("count_age", count_age)
# 并且
    result1 = session.scalars(
        select(User).where(and_(User.age > 25, User.city == "北京"))
    ).all()
    print(result1)
    # 或
    result2 = session.scalars(
        select(User).where(or_(User.age > 25, User.city == "北京"))
    ).all()
    print(result2)
    # 模糊
    result3 = session.scalars(select(User).where(User.name.like("张%"))).all()
    print(result3)
    # 列表
    result4 = session.scalars(select(User).where(User.city.in_(["北京", "上海"]))).all()
    print(result4)
    # 范围
    result5 = session.scalars(select(User).where(User.age.between(28, 32))).all()
    print(result5)
    users = [
        # 创建模型实例
        User(name="张三", age=25, city="北京"),
        # 创建模型实例
        User(name="李四", age=30, city="上海"),
        # 创建模型实例
        User(name="王五", age=28, city="北京"),
        # 创建模型实例
        User(name="赵六", age=35, city="广州"),
        # 执行：]
    ]
    session.add_all(users)
    session.commit()

# ---------------------------------- 多对多  --------------------------------
# 定义多对多的关联表 它不是ORM类
student_course = Table(
    "student_course",  # 关联的表名为student_course
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id"), primary_key=True),
)


class Student(Base):
    # 指定表名为users
    __tablename__ = "students"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    name: Mapped[str] = mapped_column(String(50))
    courses: Mapped[list["Course"]] = relationship(
        "Course", secondary=student_course, back_populates="students"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id},name={self.name})>"


class Course(Base):
    # 指定表名为users
    __tablename__ = "courses"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    title: Mapped[str] = mapped_column(String(50))
    students: Mapped[list["Student"]] = relationship(
        "Student", secondary=student_course, back_populates="courses"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id},name={self.title})>"


Base.metadata.create_all(engine)
with Session(engine) as session:
    student = session.scalars(select(Student).where(Student.name == "张三")).first()
    print(student.name)
    for course in student.courses:
        print(course.title)

    course = session.scalars(select(Course).where(Course.title == "数学")).first()
    print(course.title)
    for student in course.students:
        print(student.name)

 
        
with Session(engine) as session:
    course1 = Course(title="语文")
    course2 = Course(title="数学")
    course3 = Course(title="英语")
    student1 = Student(name="张三", courses=[course1, course2])
    student2 = Student(name="李四", courses=[course2, course3])
    session.add_all([student1, student2])
    session.commit() 

    
# ---------------------------------- 一对多和多对一 --------------------------------
class User(Base):
    # 指定表名为users
    __tablename__ = "users"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    name: Mapped[str] = mapped_column(String(50))
    # 定义city字段
    age: Mapped[int] = mapped_column(Integer)
    addresses: Mapped[list["Address"]] = relationship(
        "Address", back_populates="user", cascade="all,delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<User(id={self.id},name={self.name},age={self.age})>"

class Address(Base):
    # 指定表名为users
    __tablename__ = "addresses"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    email: Mapped[str] = mapped_column(String(100))
    # 给地址模型添加一个外键 外键就是别的列的主键，users.id   -------------------   一对多    --------
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    # user属性名(在代码中访问关联对象); Mapped[User] : 类型注解，表示关联的是User对象; relationship("User" 指的是告诉 SQLAlchemy让user关联到User模型; back_populates 双向关联，对应User模型中的addresses属性
    user: Mapped[User] = relationship("User", back_populates="addresses")

    def __repr__(self) -> str:
        return f"<Address(id={self.id},name={self.email})>"

with Session(engine) as session:
    # 通过用户级联查询地址列表
    user = session.scalars(select(User).where(User.name == "赵六")).first()
    print("user.name", user.name)
    for address in user.addresses:
        print("user.address", address)

    address = session.scalars(
        select(Address).where(Address.email == "zhaoliu1@qq.com")
    ).first()
    print("address", address.email)
    print("address.user", address.user)

with Session(engine) as session:
    user = User(
        nam e="赵六",
        age=35,
        addresses=[Address(email="zhaoliu1@qq.com"), Address(email="zhaoliu2@qq.com")],
    )
    session.add(user)
    session.commit()


# ------------------------ 删除数据 ------------------------------  
with Session(engine) as session:
    user = session.scalar(select(User.name).where(User.name == "Nick"))
    print(user, type(user))
# 删除数据库中所有的由Base管理的表，包括数据和表结构，相当于清空整个数据库
# Base.metadata.drop_all(engine)

Base.metadata.create_all(engine)


with Session(engine) as session:
    user = session.scalars(select(User).where(User.name == "张三")).first()
    if user:
        # 从会话中标识删除对象
        session.delete(user)
        # 提交事务，写入数据库
        session.commit()
    # 删除年龄小于50岁的所有的用户，返回影响行数
    deleted = session.execute(delete(User).where(User.age < 50)).rowcount
    print("deleted", deleted)
    session.commit()

#  ------------------------ 更新数据 ------------------------------
with Session(engine) as session:
    # user = session.scalars(select(User).where(User.name == "张三")).first()
    # if user:
    #    user.age = 26
    #    user.city = '北京'
    #    session.commit()
    # 批量更新------------ 执行批量的UPDATE语句
    session.execute(update(User).where(User.age > 10).values(age=30, city="新城市"))
    session.commit()

#  ------------------------ 查询数据 ------------------------------
with Session(engine) as session:
    # 执行查询表的全部数据
    all_users = session.scalars(select(User)).all()
    print(all_users)
    # 执行查询并取第一条结果
    first = session.scalars(select(User, User.id, User.name)).first()
    print(first)
    # 查询单条
    by_id = session.get(User, 1)
    print(by_id)
    # 执行查询
    zhang = session.scalars(select(User).where(User.name == "张三")).first()
    print(zhang)
    young = session.scalars(select(User).where(User.age < 30)).all()
    print(young)
    top2 = session.scalars(select(User).order_by(desc(User.age)).limit(2)).all()
    print(top2)
    # 查询用户ID的总数量
    count = session.execute(select(func.count(User.id))).scalar_one()
    print(count)

 execute_user = session.execute(select(User)).first()
    print(
        execute_user, type(execute_user)
    )  # (<User(id=1,name=张三,age=25,city=北京)>,)
scalars_user = session.scalars(select(User)).first()
    print(scalars_user, type(scalars_user))  # <User(id=1,name=张三,age=25,city=北京)>
增加用户
with Session(engine) as session:
    session.add(User(name="张三", age=25, city="北京"))
    session.commit()

    session.add_all(
        [
            User(name="李四", age=25, city="北京"),
            User(name="王五", age=25, city="北京"),
            User(name="赵六", age=25, city="北京"),
        ]
    )
    session.commit()


class Product(Base):
    __tablename__ = "products"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    name: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True, index=True
    )
    # 定义price字段
    price: Mapped[float]
    # 定义price字段
    is_available: Mapped[bool] = mapped_column(default=True)
    # 创建时间 仅在INSERT的时候设置 UPDATE不变
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,  # 数据库类型 是时间戳类型
        server_default=func.current_timestamp(),  # 默认值是DEFAULT CURRENT_TIMESTAMP
        nullable=False,  # 不能为空
    )
    # 创建时间
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,  # 数据库类型 是时间戳类型
        server_default=func.current_timestamp(),  # 默认值是DEFAULT CURRENT_TIMESTAMP
        onupdate=func.current_timestamp(),  # 在数据更新时会自动更新为最新的时间戳
        nullable=False,  # 不能为空
    )

    def __repr__(self) -> str:
        return f"<Product(id={self.id},name='{self.name}',price={self.price})>"


Base.metadata.create_all(engine)


更新时间  没有更新取创建时间 更新的时候 取更新时间
# 定义用户模型类，继承自Base
# Column 旧写法，传统的sqlalchemy1.x的用法
# city: Mapped[str] = mapped_column(String(50)) 新写法 是sqlalchemy2推荐的类型注解风格
class User(Base):
    # 指定表名为users
    __tablename__ = "users"
    # 定义ID主键字段，类型为Integer
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 定义name字段，类型为String(50)
    name: Mapped[str] = mapped_column(String(50))
    # 定义city字段
    age: Mapped[int] = mapped_column(Integer)


# ----------------------- Session（会话）--------------------------------------------
# 创建所有的模型定义的表(仅首次运行的时候才需要), create_all应该在首次建表的时候执行 
# 首次运行需要执行create_all创建表，因为这个时候数据库里没有表，需要创建, 第二次运行的时候，不需要执行create_all，因为这个时候表已经存在了，重复执行没有意义。但是重复可以可以
# create_all是幂等的
#   如果表已经存在，不会重复创建，也不会报错
Base.metadata.create_all(engine)

# 创建用户类的实例
user = User(name="Bob", city="北京")
# 使用with上下文管理器来开启一个Session会话
# 手工提交
with Session(engine) as session:
    # 将新的用户对象user添加到session会话中(这个时候user处于待提交的状态)
    session.add(user)
    # 提交session,将新增用户真正写入数据库，别的用户也可以看到
    session.commit()
    # 事务结束了
    # 当你再次add的时候又会自动开启事务
    # session.add(user3)
    # 再次提交的时候又会结束
    # session.commit()



# 创建用户类的实例
user = User(name="Bob", city="北京")
# 使用with上下文管理器来开启一个Session会话
# 手工提交
with Session(engine) as session:
    # 将新的用户对象user添加到session会话中(这个时候user处于待提交的状态)
    session.add(user)
    # 提交session,将新增用户真正写入数据库，别的用户也可以看到
    session.commit()


user = User(name="Alice", city="上海")
# session代表一个和数据库的连接
with Session(engine) as session:
    # 在session会话中，进入一个自动事务块 这是第一种自动提交 的方式
    with session.begin():
        # 向会话中添加对象user,此时user是待提交的状态
        session.add(user)
    # 如果是用sessin.begin()开启的事件，当事务结束后会自动提交，不需要调用session.commit()，因为内部会自动调用


from sqlalchemy.orm import sessionmaker

# 创建SessionFactory工厂，指定绑定的引擎
SessionFactory = sessionmaker(bind=engine)
user = User(name="张三", city="重庆")
# 使用SessionFactory工厂的begin方法，自动管理事务与Session生命周期
with SessionFactory.begin() as session:
    # 添加user到会话中，当退出with的时候事务会自动提交
    session.add(user)

对比维度                方式一session.begin()       方式二sessionmaker.begin()
核心区别            先创建session,再手动开启事务块    工厂直接创建session并自动开启事务
session生命周期     由with Session(engine)管理       由with SessionFactory.begin()管理
事务控制           嵌套在session内部，可以多次begin   从创建到退出全程一个事务
"""
