import requests
import time


class SSEClient:
    def __init__(self, url):
        self.url = url
        self.session = requests.Session()

    def listen(self):
        try:
            # 向服务器发送GET请求，开启流式接收
            response = self.session.get(self.url, stream=True)
            # 定义缓冲区存储未处理的文本数据
            buffer = ""
            # 循环遍历服务器回传的数据块
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    # 将字节解码为字符串并追加加缓存区内
                    buffer += chunk.decode("utf-8")
                    # 只要缓存区内包含完整的事件(以\n\n结尾)就处理
                    while "\n\n" in buffer:
                        # 以第一个\n\n作为分界，分离第一个完整的事件文本
                        event_text, buffer = buffer.split("\n\n", 1)
                        # 处理当前事件的文本  data: 这是默认消息
                        self.process_event(event_text)
        except KeyboardInterrupt:
            print(f"客户端停止")
        except Exception as e:
            print("连接错误", e)

    # 普通消息   data: 这是默认消息
    # 自定义消息 event: ping\ndata: ping at 1782637784.367134
    def process_event(self, event_text):
        # 初始化事件字典
        event = {
            "data": "",  # 事件的数据内容
            "event": "message",  # 事件类型，默认为message
            "id": None,  # 事件ID
            "retry": None,  # 重连间隔
        }
        for line in event_text.split("\n"):
            # 数据
            if line.startswith("data:"):
                event["data"] = line[5:].strip()
            # 事件类型
            elif line.startswith("event:"):
                event["event"] = line[6:].strip()
            # 事件ID
            elif line.startswith("id:"):
                event["id"] = line[3:].strip()
            # 重连间隔
            elif line.startswith("retry:"):
                event["retry"] = line[6:].strip()
            # 注释
            elif line.startswith(":"):
                continue
        print(f"事件类型:{event['event']}")
        print(f"事件数据:{event['data']}")
        print(f"事件ID:{event['id']}")


client = SSEClient("http://127.0.0.1:8000/events")
print("连接SSE服务器")
client.listen()
