from fastapi import (
    FastAPI,
    Query,
    HTTPException,
    APIRouter,
    File,
    Form,
    UploadFile,
    Request,
    Header,
    Depends,
    Security,
    BackgroundTasks,
)
from fastapi.security import APIKeyHeader
from fastapi.responses import JSONResponse
from typing import Optional
import uvicorn
from pydantic import BaseModel, Field
from pathlib import Path
import sqlite3
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

# 创建应用，可配置全局标题与版本
app = FastAPI(
    title="示例 API",
    version="0.1.0",
    description="教学用示例，实际项目可写更完整的说明。",
)


@app.get(
    "/health1",
    tags=["系统"],
    summary="健康检查1",
    description="用于负载均衡或监控探活，返回服务是否可用1。",
)
def health1():
    return {"status": "ok"}


@app.get(
    "/health2",
    tags=["系统"],
    summary="健康检查2",
    description="用于负载均衡或监控探活，返回服务是否可用2。",
)
def health2():
    return {"status": "ok"}


@app.get(
    "/user1",
    tags=["用户"],
    summary="健康检查1",
    description="用于负载均衡或监控探活，返回服务是否可用1。",
)
def user1():
    return {"status": "ok"}


@app.get(
    "/user2",
    tags=["用户"],
    summary="健康检查2",
    description="用于负载均衡或监控探活，返回服务是否可用2。",
)
def user2():
    return {"status": "ok"}


uvicorn.run(app, host="127.0.0.1", port=8000)
"""
DB_PATH = "demo.db"

conn = sqlite3.connect(DB_PATH)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 连接SQLite数据库
    conn.execute("CREATE TABLE IF NOT EXISTS users(id INT,name TEXT)")
    conn.execute("INSERT OR REPLACE INTO users VALUES(1,'张三'),(2,'李四')")
    conn.commit()  # 提交事务
    yield
    conn.close()  # 关闭连接


app = FastAPI(lifespan=lifespan)


@app.get("/users/{user_id}")
def get_user(user_id: int):
    cur = conn.execute("SELECT id,name FROM users WHERE id=?", (user_id,))
    # 获取第一条查询结果
    row = cur.fetchone()
    if not row:
        return {"error": "用户不存在"}
    return {"id": row["id"], "name": row["name"]}



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有的来源访问，生产环境推荐写具体域名
    allow_credentials=True,  # 允许客户端发送cookie等凭证信息
    allow_methods=["*"],  # 允许所有的HTTP方法
    allow_headers=["*"],  # 允许 所有的客户请求头
)

uvicorn.run(app, host="127.0.0.1", port=8000)

def send_email(email: str, content: str):
    print(f"[在后台]发邮件给{email}:{content}")


@app.post("/notify")
def notify_user(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, "你有一条新的通知")
    return {"message": "通知已经提交"}




DB_PATH = "demo.db"


# 初始化数据库，创建users表并往里面插入二条测试数据
def init_db():
    # 连接SQLite数据库
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS users(id INT,name TEXT)")
    conn.execute("INSERT OR REPLACE INTO users VALUES(1,'张三'),(2,'李四')")
    conn.commit()  # 提交事务
    conn.close()  # 关闭连接


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 在应用启动阶段调用数据库初始化函数
    init_db()
    yield
    print("FastAPI服务器关闭后")


# 创建FastAPI应用，并且指定使用lifespan生命周期管理
app = FastAPI(lifespan=lifespan)


def get_db():
    # 连接SQLite数据库
    conn = sqlite3.connect(DB_PATH)
    # 设置查询返回的第一行都以字典dict的形式表示，支持通过列名获取数据
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


@app.get("/users/{user_id}")
def get_user(user_id: int, conn=Depends(get_db)):
    cur = conn.execute("SELECT id,name FROM users WHERE id=?", (user_id,))
    # 获取第一条查询结果
    row = cur.fetchone()
    if not row:
        return {"error": "用户不存在"}
    return {"id": row["id"], "name": row["name"]}


uvicorn.run(app, host="127.0.0.1", port=8000)

# 定义从请求头中X-API-Key读取API KEY的规则
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


# 定义依赖函数，检验APIKEY,无效则抛出403
def verify_api_key(api_key=Security(api_key_header)):
    if not api_key or api_key != "sk-123456":
        raise HTTPException(status_code=403, detail="无效的API-KEY")
    return api_key


@app.get("/protected/{user_id}")
def read_protected(user_id: int, api_key: str = Depends(verify_api_key)):
    return {
        "message": "已经通过校验，API KEY正确",
        "user_id": user_id,
        "key_prefix": api_key[:8] + "...",
    }


@app.get("/public")
def read_public():
    return {"message": "公开接口"}





def get_current_user_id(x_user_id: str = Header(None)):
    if not x_user_id:
        raise HTTPException(status_code=401, detail="请用户提供X-User-Id请求头")
    return {"user_id": x_user_id}


@app.get("/me")
def read_me(user: dict = Depends(get_current_user_id)):
    return {"message": f"当前用户:{user['user_id']}"}


@app.get("/public")
def read_public():
    return {"message": "公开接口"}


uvicorn.run(app, host="127.0.0.1", port=8000)


def pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


def search_params(pg: dict = Depends(pagination), keyword: str | None = None):
    return {**pg, "keyword": keyword or ""}


@app.get("/items")
def read_items(params: dict = Depends(search_params)):
    return params





# 定义依赖函数，返回公共的查询参数
def common_params(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}


@app.get("/items")
def read_items(commons: dict = Depends(common_params)):
    return commons


@app.get("/users/{user_id}")
def get_user(user_id):
    return {"user_id": user_id}


uvicorn.run(app, host="127.0.0.1", port=8000)



UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


class UserModel(BaseModel):
    pass


# 总结 FastAPI可以自动识别参数，主要看类型，顺序没关系
# 注入对象随便放，路径参数必须写，查询参数一般会给默认值。请求体用pydantic
# 默认情况下pydantic模型默认就是请求体，不是Query
@app.get("/users/{user_id}")
def endpoint(
    request: Request,  # 识别为注入请求对象，类型为Request
    user_id: int,  # 识别为路径参数，无默认值 与路径同名
    quer: str,  # 识别为查询参数(有默认值)
    body: UserModel,  # 识别为请求体(Pydantic模型类)
    token: str = Header(),  # 从请求头中取字段的值
    name: str = Form(),  # 表单字段
    file: UploadFile = File(),  # 上传文件
):
    all_cookies = request.cookies
    print(all_cookies)
    pass


# def client_info(request: Request):中的request不应该是接口传递的参数么，怎么就变成请求对象了呢？
# 怎么单独设置响应头
# 其实这里的参数原理和Nest.js里的比较类似
# request:Request 不是接口传递的参数，而是FastAPI自动注入的请求对象
# Request对象是服务器自动创建的，代表当前的请求的上下文信息
# 参数可能是路径参数，也可能是查询参数，也可能是注入的请求对象
# FastAPI通过类型声明和默认值识别参数来源，并不依赖位置顺序
@app.get("/client-info")
def client_info(request: Request):
    host = request.client.host if request.client else ""
    # 1.如果你直接返回字典的话，FastAPI会自动添加默认的响应头
    return {"host": host, "path": request.url.path}


@app.get("/custom-json")
def custom_json(request: Request):
    return JSONResponse(
        status_code=401,
        content={"error": "未授权"},
        headers={"X-Custom-Header": "Custom-Header"},  # 自定义响应头
    )


@app.post("/save")
async def save_file(file: UploadFile = File(...)):
    # 对上传的文件名进行安全处理，只保留文件名，防止路径穿越
    safe_name = Path(file.filename or "unnamed").name
    dest = UPLOAD_DIR / safe_name
    content = await file.read()
    dest.write_bytes(content)
    return {"saved_as": str(dest), "size": len(content)}


@app.post("/upload-many")
async def upload_many(files: list[UploadFile] = File(...)):
    # 用于保存所有的文件名
    names = []
    # 用于统计总字节数
    total = 0
    # 遍历每个上传的文件
    for f in files:
        # 读取当前的文件的内容
        chunk = await f.read()
        # 累加当前文件的内容的字节数量
        total += len(chunk)
        # 将当前的文件名添加到列表中，没有文件名则为空字符串
        names.append(f.filename or "")
    # 返回上传文件的总数，所有的文件名列表以及总字节数
    return {"count": len(files), "filenames": names, "total_bytes": total}


@app.post("/upload")
async def upload_one(file: UploadFile = File(..., description="必须上传的文件")):
    # 异步读取上传的文件的内容
    data = await file.read()
    size = len(data)
    return {"filename": file.filename, "size_bytes": size}


@app.post("/submit")
async def submit(
    # 接收表单提交的name字段 类型为str
    # name:str = Form()告诉
    name: str = Form(),
    # 接收表单提交的email字段 类型为str
    email: str = Form(),
    # 接收上传文件avatar,可以为None,类型为UploadFile
    avatar: UploadFile | None = File(None),
):
    if avatar:
        return {
            "name": name,
            "file": avatar.filename,
            "content_type": avatar.content_type,
        }
    return {"name": name, "file": None}


uvicorn.run(app, host="127.0.0.1", port=8000)


user_router = APIRouter(prefix="/users", tags=["用户"])


@user_router.get("/")
def list_users():
    return [{"id": 1, "name": "张三"}, {"id": 2, "name": "李四"}]


@user_router.get("/{user_id}")
def get_user(user_id: int):
    return {"id": user_id, "name": "张三"}


# 挂载到主应用里
app.include_router(user_router)

uvicorn.run(app, host="127.0.0.1", port=8000)



class Item(BaseModel):
    name: str


@app.get("/sync")
def read_sync():
    return {"mode": "sync"}


@app.post("/async", status_code=201)
async def create_async(item: Item):
    return {"created": True, "name": item.name}



# 商品数据库
items_db = {}
# 下一个新增加商品的ID
next_id = 1


# 定义商品模型
class Item(BaseModel):
    name: str
    price: float
    description: str = ""


# 获取所有的的商品
@app.get("/items")
def list_items():
    return {"items": [{"id": k, **v.model_dump()} for k, v in items_db.items()]}


# 创建商品，ID会自动增加
@app.post("/items")
def create_item(item: Item):
    global next_id
    items_db[next_id] = item
    result_id = next_id
    next_id += 1
    return {"message": "创建成功", "id": result_id, "item": item}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="商品不存在")
    return {"id": item_id, **items_db[item_id].model_dump()}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="商品不存在")
    items_db[item_id] = item
    return {"message": "更新成功", "id": item_id, "item": item}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="商品不存在")
    del items_db[item_id]
    return {"message": "删除成功"}




# 请求体 name长度在1到100之间，价格必须大于0
class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


# 响应体 仅包含要暴露的字段
class ItemOut(BaseModel):
    name: str
    price: float
    id: int


# POST请求 item会自动从请求体中解析并做类型校验
@app.post("/items", response_model=ItemOut)
def create_item(item: ItemIn):
    saved = ItemOut(id=1, name=item.name, price=item.price)
    return saved



@app.get("/")
def read_root():
    return {"message": "hello fastapi"}


# 路径参数，写在花括号里面的，与函数参数同名
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}


# 查询参数，有默认值和函数参数，未在路径中出现的就是查询参数
@app.get("/users/{gender}")
def get_users(gender, skip: int = 0, limit: int = 10):
    return {"gender": gender, "skip": skip, "limit": limit}



@app.get("/search")
def search(
    # q可选 最大长度是50  skip有默认值0并且必须 大于等于0 ge=greater than and equal,limit默认值是10，大于等于1，小于等于100
    q: Optional[str] = Query(None, max_length=50, description="关键词"),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
):
    return {"q": q, "skip": skip, "limit": limit}
"""

uvicorn.run(app, host="127.0.0.1", port=8000)

# 安装的时候 uvicorn和uvicorn[standard] 区别是什么呢 我在mac上安装uvicorn[standard]  报no matches found呢
# 区别在于是否包含高性能的额外依赖包
# uv add uvicorn 安装的基础版，是最精简的，只会安装uvicorn本身和它的python依赖，功能完整，但性能不是最好的
# uv add uvicorn[standard] 安装uvicorn和一组推荐的高性能额外依赖，可以提升性能
# 在MAC里安装 uv add uvicorn[standard]可能会报错，应该改为 uv add "uvicorn[standard]"
# 你把uvicorn[standard]用双引号包裹起来，告诉 zsh这个[]是一个普通字符串

#  区别         FASTAPI                Flask
#  定位       高性能的API框架      轻量级的WEB框架
#  速度       非常快 异步ASGI      比较慢 同步的WSGI
#  异步      原生支持async/await   需要额外处理，需要额外安装一些库来支持
#  类型提示   强制使用，自动校验     需要手工配置，无自动校验
#  文档       支持Swagger UI         无
# .....
