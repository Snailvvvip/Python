import urllib.request
import urllib
import json
import urllib.parse
import urllib.error

"""
# 向网址服务器发送GET请求，使用with可以确保连续自动关闭
with urllib.request.urlopen("https://httpbin.org/get") as response:
    # 读取响应并解码为UTF-8字符串
    html = response.read().decode("utf-8")
    print(f"状态码:{response.status}")
    print(f"html:{html}")


params = {"q": "python", "page": 1, "limit": 10}
# 将字典编码为查询字符串
query = urllib.parse.urlencode(params)
print("query", query)
url = f"https://httpbin.org/get?{query}"

with urllib.request.urlopen(url) as response:
    # 读取响应并解码为UTF-8字符串
    html = response.read().decode("utf-8")
    print(f"状态码:{response.status}")
    print(f"html:{html}")


data = json.dumps({"name": "张三", "age": 25}).encode("utf-8")
print("data", data)
# 构造POST请求对象
req = urllib.request.Request(
    "https://httpbin.org/post",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(req) as response:
    # 读取响应并解码为UTF-8字符串
    html = response.read().decode("utf-8")
    print(f"状态码:{response.status}")
    print(f"html:{html}")

headers = {
    "User-Agent": "MyAPP/1.0",
    "Accept": "application/json",
    "Authorization": "Bearer your-token",
}
req = urllib.request.Request("https://httpbin.org/headers", headers=headers)
try:
    with urllib.request.urlopen(req, timeout=10) as response:
        # 读取响应并解码为UTF-8字符串
        html = response.read().decode("utf-8")
        print(f"状态码:{response.status}")
        print(f"html:{html}")
except urllib.error.URLError as e:
    print(f"请求失败:{e.reason}")


# 导入常用解析函数
from urllib.parse import urlparse, urlencode, quote, unquote, parse_qs

url = "https://api.example.com/users?page=1"
# 把url地址解析为各个部分
result = urlparse(url)
# 协议 主机名 路径 查询参数
print("urlparse.result", result)
# urlencodes可以把字典编码为查询字符串 q=python&page=1
print(urlencode({"q": "python", "page": 1}))

encoded = quote("特殊<字符>测试")
print(
    "encoded", encoded
)  # %E7%89%B9%E6%AE%8A%3C%E5%AD%97%E7%AC%A6%3E%E6%B5%8B%E8%AF%95
print(unquote(encoded))  # 特殊<字符>测试


print(parse_qs("q=python&page=1&q=java"))

import urllib.request
import urllib.error

try:
    # 请求会返回 404 的测试地址
    with urllib.request.urlopen("https://httpbin.org/status/404") as response:
        print(response.read())
except urllib.error.HTTPError as e:
    print(f"HTTP错误: {e.code} {e.reason}")
except urllib.error.URLError as e:
    print(f"HTTP错误:  {e.reason}")

import urllib.request
import os


def download_file(url, save_path):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    try:
        urllib.request.urlretrieve(url, save_path)
    except Exception as e:
        print(f"下载失败")


download_file("https://www.baidu.com", "html/baidu.html")
"""
## 跨域
##跨域是浏览器的限制。只有浏览器才会有这个问题，服务器端的python代码是没有这个问题的
# urlopen 可以请求任何域名，没有限制


# 浏览器 fetch("http://other-domain.com/api")
