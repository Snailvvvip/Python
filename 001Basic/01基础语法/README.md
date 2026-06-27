

```json
{
 "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter",
    "editor.formatOnSave": true
  }
}
```
WINDOWS
```json
{
  "code-runner.executorMap": {
    "python": "set PYTHONIOENCODING=utf8 && uv run $fullFileName",
}
```

MACOS
```json
{
  "code-runner.executorMap": {
    "python": "export PYTHONIOENCODING=utf8 && python3 -u $fullFileName",
}
```
D:\projects\python_system\1.python\my_script.py

Ctrl+Alt+N 也可以运行当前的python文件

如何判断源代码是否有改动,是否要生成新的pyc文件
在python
默认情况下比较 源文件的修改时间(mtime modify time)和pyc文件头部保存的时间戳
但其实在python3.7以后 pyc头部也可以支持hash哈希校验模式 --check-hash-based-pycs


## python中int float str tuple都是对象吗？在内存中怎么存的？
是的
在Python中一切皆对象
每个对象一般分为二部分
头部信息(Header) 元数据固定大小
引用计数 用于垃圾回收 记录有多少个变量引用了这个对象
数据(data) 实际存储的值
a = 10