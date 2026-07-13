from starlette.applications import Starlette
from starlette.responses import JSONResponse, HTMLResponse, PlainTextResponse, Response
from starlette.routing import Route
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware

"""

async def api_handler(request):
    return JSONResponse({"data": "ok"})


routes = [
    Route("/api", endpoint=api_handler),
]
# 中间件列表，允许所有的来源
middleware = [Middleware(CORSMiddleware, allow_origins=["*"])]
app = Starlette(routes=routes, middleware=middleware)


async def homepage(request):
    return JSONResponse({"message": "Hello, Startlette"})


async def greet(request):
    # 获取路径参数中的name
    name = request.path_params["name"]
    return JSONResponse({"greet": f"你好,{name}"})


async def get_post(request):
    # 获取路径参数中的name
    user_id = request.path_params["user_id"]
    post_id = request.path_params["post_id"]
    return JSONResponse({"user_id": user_id, "post_id": post_id})


async def search(request):
    # 获取路径参数中的name
    q = request.query_params.get("q", "")
    page = request.query_params.get("page", "1")
    size = request.query_params.get("size", "10")
    return JSONResponse({"q": q, "page": page, "size": size})


async def create_user(request):
    # 解析JSON请求体为字典
    data = await request.json()
    name = data.get("name", "")
    age = data.get("age", 18)
    return JSONResponse({"name": name, "age": age})


async def json_view(request):
    return JSONResponse({"key": "value"})


async def html_view(request):
    return HTMLResponse("<h1>hello</h1>")


async def text_view(request):
    return PlainTextResponse("纯文本内容")


async def custom_view(request):
    return Response(
        content="custom_view", status_code=201, headers={"X-Custom": "my-header"}
    )


routes = [
    Route("/", endpoint=homepage),
    Route("/api/user", endpoint=create_user),
    Route("/search", endpoint=search),
    Route("/hello/{name}", endpoint=greet),
    Route("/user/{user_id}/post/{post_id}", endpoint=get_post),
    Route("/json", endpoint=json_view),
    Route("/html", endpoint=html_view),
    Route("/text", endpoint=text_view),
    Route("/custom", endpoint=custom_view),
]
app = Starlette(routes=routes)

# uvicorn star:app --reload
# uvicorn star:app
# uvicorn star:app --host 127.0.0.1 --port 8080 --reload

# curl -X POST http://127.0.0.1:8080/api/user -H "Content-Type: application/json" -d '{"name":"zs","age":25}'
# @app.route()用法在Starlette 1.0版本之后被移除了，现在只能用routes参数来注册路由
curl -v http://127.0.0.1:8000/api
"""


# 根路径
async def index(request):
    return JSONResponse(
        {
            "message": "Starlette 入门示例",
            "docs": "/hello/{name}, /search?q=xxx, POST /api/echo",
        }
    )


# 路径参数示例
async def greet(request):
    name = request.path_params.get("name", "访客")
    return JSONResponse({"greeting": f"你好, {name}!"})


# 查询参数示例
async def search(request):
    q = request.query_params.get("q", "")
    return JSONResponse({"query": q, "results": []})


# POST JSON 示例
async def echo(request):
    data = await request.json()
    return JSONResponse({"echo": data})


# 路由定义
routes = [
    Route("/", endpoint=index),
    Route("/hello/{name}", endpoint=greet),
    Route("/search", endpoint=search),
    Route("/api/echo", endpoint=echo, methods=["POST"]),
]

# CORS 中间件
middleware = [
    Middleware(CORSMiddleware, allow_origins=["*"]),
]

# 创建应用
app = Starlette(routes=routes, middleware=middleware)
