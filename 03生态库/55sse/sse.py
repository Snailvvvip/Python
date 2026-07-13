# 导入 Flask 所需的模块
from flask import Flask, Response, render_template_string

# 导入 time 模块用于延时
import time

# 导入 json 模块用于格式化数据
import json

# 导入 datetime 获取当前时间
from datetime import datetime

# 创建一个 Flask 应用实例
app = Flask(__name__)

# 定义 HTML 客户端页面，嵌入 Python 代码的字符串中
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>SSE 演示</title>
    <style>
        /* 页面样式 */
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
        }
        #status {
            padding: 10px;
            margin: 10px 0;
            border-radius: 4px;
            font-weight: bold;
        }
        .connected {
            background-color: #d4edda;
            color: #155724;
        }
        .disconnected {
            background-color: #f8d7da;
            color: #721c24;
        }
        button {
            padding: 10px 20px;
            margin: 5px;
            font-size: 16px;
            cursor: pointer;
            border: none;
            border-radius: 4px;
            background-color: #007bff;
            color: white;
        }
        button:hover {
            background-color: #0056b3;
        }
        #messages {
            border: 1px solid #ddd;
            padding: 20px;
            height: 400px;
            overflow-y: auto;
            margin-top: 20px;
            background-color: #fafafa;
        }
        .message {
            margin: 5px 0;
            padding: 8px;
            border-radius: 4px;
            background-color: #e9ecef;
        }
        .message.info {
            background-color: #d1ecf1;
            color: #0c5460;
        }
        .message.data {
            background-color: #d4edda;
            color: #155724;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Server-Sent Events 演示</h1>
        <div id="status" class="disconnected">状态: 未连接</div>
        <button onclick="connectSSE()">连接</button>
        <button onclick="disconnectSSE()">断开</button>
        <div id="messages"></div>
    </div>
    
    <script>
        // 用于存储 EventSource 对象
        let eventSource;
        
        // 连接 SSE 服务器
        function connectSSE() {
            // 创建 EventSource 实例并连接到 /stream
            eventSource = new EventSource('/stream');
            
            // 监听连接成功事件
            eventSource.onopen = function(e) {
                updateStatus('已连接', 'connected');
                addMessage('连接已建立', 'info');
            };
            
            // 监听收到服务端消息事件
            eventSource.onmessage = function(e) {
                // 显示收到的消息内容
                addMessage('收到消息: ' + e.data, 'data');
            };
            
            // 监听连接错误事件，断线会自动重连
            eventSource.onerror = function(e) {
                updateStatus('连接错误', 'disconnected');
                addMessage('连接错误，尝试重连...', 'info');
            };
        }
        
        // 断开 SSE 连接
        function disconnectSSE() {
            if (eventSource) {
                // 关闭 EventSource 连接
                eventSource.close();
                updateStatus('已断开', 'disconnected');
                addMessage('连接已关闭', 'info');
            }
        }
        
        // 在页面添加一条消息
        function addMessage(text, type) {
            const messagesDiv = document.getElementById('messages');
            const messageDiv = document.createElement('div');
            messageDiv.className = 'message ' + type;
            messageDiv.textContent = new Date().toLocaleTimeString() + ' - ' + text;
            messagesDiv.appendChild(messageDiv);
            // 自动滚动到消息底部
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }
        
        // 更新界面连接状态显示
        function updateStatus(text, className) {
            const statusDiv = document.getElementById('status');
            statusDiv.textContent = '状态: ' + text;
            statusDiv.className = className;
        }
    </script>
</body>
</html>
"""


# 路由根路径，返回 HTML 客户端页面
@app.route("/")
def index():
    """
    首页：返回包含 SSE 客户端的 HTML 页面
    """
    # 渲染字符串形式的 HTML 页面
    return render_template_string(HTML_PAGE)


# 定义 SSE 流式端点
@app.route("/stream")
def stream():
    """
    SSE 流端点
    持续向客户端推送数据
    """

    def generate():
        """
        生成器函数：生成 SSE 事件流
        """
        # 向客户端推送初始连接成功消息
        yield f"data: 连接成功！欢迎使用 SSE 服务\n\n"

        # 用于计数已发送消息次数
        count = 0

        try:
            # 无限循环，持续向客户端推送数据
            while True:
                # 间隔 1 秒推送一次数据
                time.sleep(1)

                # 消息计数器加一
                count += 1

                # 获取当前服务器时间
                current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # 组装 SSE 消息格式内容
                # data: 消息内容\n\n
                message = f"data: 服务器时间: {current_time}，已发送 {count} 条消息\n\n"
                yield message

        except GeneratorExit:
            # 生成器关闭（客户端断开）时执行
            print("客户端断开连接")
        except Exception as e:
            # 发生异常时输出异常信息
            print(f"生成流时出错: {e}")

    # 返回 SSE 响应，设置必要响应头
    return Response(
        generate(),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",  # 禁止缓存
            "Connection": "keep-alive",  # 保持连接不断开
            "X-Accel-Buffering": "no",  # 禁用 Nginx 缓冲（如有需要）
        },
    )


# 如果文件作为主程序运行，则启动 Flask 服务器
if __name__ == "__main__":
    # 调试模式启动，开启多线程，监听5000端口
    app.run(debug=True, threaded=True, port=5000)
