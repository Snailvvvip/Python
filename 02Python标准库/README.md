
这里 Path(__file__).resolve() 不是拿到当前 文件的绝对路径的意思嘛。 
为什么 Path(__file__).resolve().parent 就是代表项目根目录呢？(假设当前这个文件嵌套的文件夹层级很深)

Path(__file__).resolve().parent不一定是项目的根目录，它只是当前文件的父目录
只是说如果__file__是放在根目录下面的时候，它的父目录才会指向根目录

一般Path(__file__)这样的代码都是写在启动文件里面的，而启动文件一般都是放在根目录下面的


当vscode打开某个目录时，终端的工作目录 os.getcwd() = 打开的目录
python相对路径的起点也就是这个目录


uv也可以配置镜像源 有三种
全局 C:\Users\rensh\.config\uv\uv.toml
项目级 pyproject.toml
临时配置 uv add pymysql --index https://pypi.tuna.tsinghua.edu.cn/simple

