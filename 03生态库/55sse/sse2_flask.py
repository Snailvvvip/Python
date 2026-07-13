# 导入 Flask、Response、render_template_string
from flask import Flask, Response, render_template_string

# 导入 time 标准库
import time

# 导入 json 标准库
import json

# 导入 datetime，用于获取当前时间
from datetime import datetime

# 创建 Flask 应用实例
app = Flask(__name__)

# 定义前端 HTML 页面，用于展示 SSE 功能
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>SSE 自定义事件演示</title>
    <style>
        body { font-family: Arial; margin: 40px; }
        #messages { border: 1px solid #ccc; padding: 20px; height: 400px; overflow-y: auto; }
        .message { margin: 5px 0; padding: 8px; background: #f5f5f5; }
        .event { background: #e3f2fd; }
        .data { background: #e8f5e9; }
    </style>
</head>
<body>
    <h1>SSE 自定义事件演示</h1>
    <button onclick="connect()">连接</button>
    <button onclick="disconnect()">断开</button>
    <div id="messages"></div>
    
    <script>
        let eventSource;
        
        function connect() {
            eventSource = new EventSource('/stream');
            
            // 监听默认的 message 事件
            eventSource.onmessage = function(e) {
                addMessage('默认消息: ' + e.data, 'data');
            };
            
            // 监听自定义事件 'update'
            eventSource.addEventListener('update', function(e) {
                const data = JSON.parse(e.data);
                addMessage(`更新事件: ${data.message} (时间: ${data.timestamp})`, 'event');
            });
            
            // 监听自定义事件 'heartbeat'
            eventSource.addEventListener('heartbeat', function(e) {
                addMessage('心跳: ' + e.data, 'data');
            });
        }
        
        function disconnect() {
            if (eventSource) {
                eventSource.close();
            }
        }
        
        function addMessage(text, type) {
            const div = document.getElementById('messages');
            const msg = document.createElement('div');
            msg.className = 'message ' + type;
            msg.textContent = new Date().toLocaleTimeString() + ' - ' + text;
            div.appendChild(msg);
            div.scrollTop = div.scrollHeight;
        }
    </script>
</body>
</html>
"""


# 设置根路由，返回前面定义的 HTML 页面
@app.route("/")
def index():
    # 返回HTML页面
    return render_template_string(HTML_PAGE)


# 定义/stream路由，SSE数据流端点
@app.route("/stream")
def stream():
    # 生成SSE事件流的生成器函数
    def generate():
        # 发送初始消息，通知连接成功
        yield f"data: 连接成功！\n\n"

        # 消息计数器初始化为0
        count = 0

        try:
            # 无限循环，不断推送数据
            while True:
                # 休眠1秒，控制推送频率
                time.sleep(1)
                # 消息计数器加1
                count += 1

                # 每2秒发送一次自定义心跳事件
                if count % 2 == 0:
                    # 格式符合SSE规范：event: 事件类型\ndata: 数据\n\n
                    yield f"event: heartbeat\ndata: 心跳 #{count}\n\n"

                # 每5秒发送一次更新事件，包含JSON数据
                if count % 5 == 0:
                    # 构造事件数据字典
                    event_data = {
                        "event_id": count,
                        "message": f"这是第 {count} 个更新事件",
                        "timestamp": datetime.now().isoformat(),
                        "data": {"value": count * 10, "random": time.time()},
                    }
                    # 使用json.dumps将事件数据转为JSON字符串
                    json_data = json.dumps(event_data, ensure_ascii=False)
                    # 发送'update'自定义事件，内容为JSON字符串
                    yield f"event: update\ndata: {json_data}\n\n"

                # 每10秒发送一次普通消息
                if count % 10 == 0:
                    yield f"data: 服务器运行中，已发送 {count} 条消息\n\n"

        # 生成器关闭时（如客户端断开连接），捕获异常
        except GeneratorExit:
            print("客户端断开连接")
        # 捕获其它异常并打印
        except Exception as e:
            print(f"生成流时出错: {e}")

    # 返回SSE响应，设置Response对象及必要的头部
    return Response(
        generate(),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"},
    )


# 主程序入口，启动Flask开发服务器
if __name__ == "__main__":
    # 启动服务，开启调试模式，多线程，端口5000
    app.run(debug=True, threaded=True, port=5000)
## 这两个事件独立触发，互不干扰
# onmessage监听默认消息(服务器未指定事件类型)
# addEventListener('update') 监听自定义事件(服务器指定 event:update)
# 两者是并行的监听器，服务器发送的消息根据是否带event字段决定触发哪个
