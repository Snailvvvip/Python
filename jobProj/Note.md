# 创建项目

1. mkdir jobProj
2. uv init
3. uv add flask  flask-sqlalchemy pymysql python-dotenv openai DrissionPage tzdata
4. uv add pdfplumber  python-docx

# 数据库
1. 创建数据库
2. 链接数据库



# 笔记

## flask 的 app.run
```python
# 启动开发服务器
# host=0.0.0.0. 表示监听所有的网络接口
# port=5000表示使用5000端口
# debug=True表示开启调试模式
# app.run(host="localhost", port=5000, debug=True)
# app.run(host="127.0.0.1", port=5000, debug=True)
# app.run(host="192.168.1.77", port=5000, debug=True)
app.run(host="0.0.0.0", port=5000, debug=True)
```





