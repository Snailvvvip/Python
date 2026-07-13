import asyncio
from sqlalchemy import Integer, String, select, text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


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
    age: Mapped[int]

    # 定义对象的字符串表示，便于调试输出
    def __repr__(self):
        # 返回格式化字符串
        return f"<User(id={self.id}, name='{self.name}, age='{self.age}')>"


async def main():
    # 创建异步引擎，连接数据库，MYSQL使用aiomysql异步驱动
    engine = create_async_engine(
        "mysql+aiomysql://root:root@127.0.0.1:3306/aidb?charset=utf8mb4",
        echo=True,
        pool_pre_ping=True,
    )
    # 异步开启事务
    async with engine.begin() as conn:
        # 根据Base定义创建所有的表
        await conn.run_sync(Base.metadata.create_all)
    # 创建异步的Session工厂，设置提交后数据不失效
    async_session = async_sessionmaker(engine, expire_on_commit=False)
    # 异步打开session会话，插入两条数据
    # async with async_session() as session:
    #    #  开启自动会话级事务，内部会自动处理提交和回滚
    #    async with session.begin():
    #        session.add_all([User(name="张三", age=25), User(name="李四", age=30)])

    async with async_session() as session:
        users = (await session.scalars(select(User).order_by(User.id))).all()
        for user in users:
            print(user)
    # 释放数据库连接资源 销毁引擎
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
