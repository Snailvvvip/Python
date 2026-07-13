from flask import Flask, Response
import time

app = Flask(__name__)


# SSE流的端点，返回一个持续发送数据的响应
@app.route("/stream")
def stream():
    # 生成器函数，持续生成SSE事件 这个函数会一直运行，直到客户端断开连接
    def generate():
        # 初始化一个计数器，用于消息的编号
        count = 0
        # 无限循环，持续发送数据给客户端
        while True:
            count += 1
            messsage = f"data: 这是第{count}条消息\n\n"
            # 使用yield以流式方式返回数据
            yield messsage
            # 等待1秒后再发送下一条消息，实现定时推送
            time.sleep(1)

    return Response(
        generate(),  # 指定一个生成器对象，
        mimetype="text/event-stream",  # 指定内容类型为SSE事件流
        headers={
            "Cache-Control": "no-cache",  # 禁用缓存
            "Connection": "keep-alive",  # 保持连接不要断开
        },
    )


# 以调试模式启动服务器，支持多线程 端口号为5000
app.run(debug=True, threaded=True, port=5000)
