import httpx

"""
# 1.发送GET请求
response = httpx.get("https://httpbin.org/get")
print("状态码：", response.status_code)
print("响应内容", response.text)
# 如果响应是JSON，会自动解析为字典或列表
data = response.json()
print(data, data.get("url"))
# 如果响应不是文本，是二进制 bytes 适合传输非文本内容
content = response.content
print("content", content)
# 获取响应头
print("Content-Type:", response.headers.get("content-type"))

# params会自动编码，中文等特殊字符也可以正确处理
params = {"name": "张三", "age": 18}
# https://httpbin.org/get?name=张三&age=18
response = httpx.get("https://httpbin.org/get", params=params)
print(response.url)
data = response.json()
print(data, data.get("args"))


json_data = {"name": "小明", "age": 20}
# 'Content-Type': 'application/json',
response = httpx.post("https://httpbin.org/post", json=json_data)
result = response.json()
print(result)


json_data = {"name": "小明", "age": 20}
# 'Content-Type': 'application/x-www-form-urlencoded',
response = httpx.post("https://httpbin.org/post", data=json_data)
result = response.json()
print(result.get("form"))

headers = {"User-Agent": "MyApp/1.0", "Accept": "application/json"}
response = httpx.get("https://httpbin.org/get", headers=headers)
data = response.json()
print(data)
# axios fetch http

with httpx.Client(base_url="https://httpbin.org", timeout=60) as client:
    r1 = client.get("/get")  # https://httpbin.org/get
    print("第1次的状态码", r1.status_code)
    r2 = client.post("/post", json={"key": "value"})  # https://httpbin.org/post
    print("第2次的状态码", r2.status_code)


# 此时响应的状态码为404，但是程序不会报错
response = httpx.get("https://httpbin.org/404")

try:
    # 如果状态码是4xx或5xx ,会抛出异常
    response.raise_for_status()
except httpx.HTTPStatusError as e:
    print("请求失败", e.response.status_code)

import asyncio


async def fetch():
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get("https://httpbin.org/get")
        print(response.json().get("url"))


async def fetch_all():
    async with httpx.AsyncClient(timeout=30) as client:
        tasks = [
            client.get("https://httpbin.org/get"),
            client.get("https://httpbin.org/delay/1"),
            client.get("https://httpbin.org/delay/2"),
        ]
        # 让上面的请求并发执行，等待全部完成后才返回responses
        responses = await asyncio.gather(*tasks)
        for r in responses:
            print(r.url, r.status_code)


# 不跟随重定向，直接拿到 302 等响应
response = httpx.get(
    "https://httpbin.org/redirect/1", follow_redirects=False, timeout=30
)
print("状态码:", response.status_code)  # 200
print("响应头中的新地址", response.headers)  #'location': '/get
# print("状态码:", response.json().get("url"))  # https://httpbin.org/get
"""

# 在请求中附带 Cookie
response = httpx.get(
    "https://httpbin.org/cookies",
    cookies={"session_id": "abc123", "user": "tom"},
    timeout=30,
)
print(response.json())
