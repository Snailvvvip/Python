import numpy as np

"""
# 用列表创建一维数组
arr = np.array([1, 2, 3, 4, 5])
# 计算数组的平均值
average = np.mean(arr)
print(arr)
print(average)




# 用列表创建一维数组
a = np.array([1, 2, 3])
print("一维数组", a)
# 用嵌套列表创建二维数组(2行2列)
b = np.array([[1, 2], [3, 4]])
print("二维数组", b)
# 创建数组的时候指定dtype为浮点数
c = np.array([1, 2, 3], dtype=float)
print(c)


py_list = [1, 2, 3]
print("列表*2", py_list * 2)
arr = np.array([1, 2, 3])
print("数组*2", arr * 2)



arr = np.array([1, 2, 3])
print("dtype", arr.dtype)  # int64

float_arr = arr.astype(float)
print("转为浮点数", float_arr, float_arr.dtype)  # [1. 2. 3.] float64

f = np.array([1, 2, 3], dtype=np.float32)
print("float32", f, f.dtype)

# 用arange创建0-11共12个元素的一维数组
arr = np.arange(12)
print("原形状", arr, arr.shape)  # (12,)
# 把一维数组reshape成3行4列的二维数组
mat = arr.reshape(3, 4)
print(mat)
print(mat.shape)
print(mat.ndim)
print(mat.size)


# 创建3行4列的全零矩阵
zeros = np.zeros((3, 4))
print("zeros\n", zeros)

ones = np.ones((2, 3), dtype=int)
print("ones\n", ones)
# 创建3阶单位的矩阵，对角线为1
eye = np.eye(3)
print("eye\n", eye)
# 创建2x2的数组，所有的元素全部为7
full = np.full((2, 2), 7)
print("full\n", full)


arange = np.arange(0, 10, 2)
print("arange", arange)
# 在1到10之间平均取10个点
linspace = np.linspace(1, 10, 10)
print("linspace", linspace)
# 在0到2PI之间取5个点，模拟x轴
x = np.linspace(9, 2 * np.pi, 5)
print(x)

# 随机数组
# 固定随种子，每次运行的结果是一样的
np.random.seed(42)
# 生成2行3列的[0,1]之间的均匀分布的随机数
rand = np.random.rand(2, 3)
print(rand)
# 生成5个[1,100]范围内的随机整数
ints = np.random.randint(1, 100, size=5)
print("randint", ints)


original = np.array(
    [
        1,
        2,
        3,
        4,
        5,
    ]
)
# asarray  输入的值如果已经是ndarray的话直接返回原对象
view_like = np.asarray(original)
print(original is view_like)
# array每次都会创建一个新数组副本
copy_arr = np.array(original)
print(original is copy_arr)
original[0] = 99

print("view_like", view_like)
print("copy_arr", copy_arr)

# 如果 有13个元素 3行 4列 会咋样

arr = np.arange(13)
# ValueError: cannot reshape array of size 13 into shape (3,4)
result = arr.reshape(3, 4)


arr = np.array([0, 1, 2, 3, 4, 5, 6, 7])
print(f"arr[3]:", arr[3])
print(f"arr[-1]:", arr[-1])
print(f"arr[1:5]:", arr[1:5])
print(f"arr[::2]:", arr[::2])
print(f"arr[::-1]:", arr[::-1])


arr = np.arange(12).reshape(3, 4)
print("原数组:\n", arr)
print("第2行:\n", arr[1, :])
print("第3列:\n", arr[:, 2])
print("子矩阵:\n", arr[0:2, 1:3])


scores = np.array([85, 92, 78, 96, 88, 75])
# 布尔索引，筛选出大于90分的分数
high = scores[scores > 90]
print("高分", high)

mid = scores[(scores >= 70) & (scores <= 90)]
print("中等", mid)

# 布尔索引赋值，把低于80分的改为80分
scores[scores < 80] = 80
print("scores", scores)

arr = np.array([10, 20, 30, 40, 50])
# 整数数组索引，取索引 0 2 3对应的元素
picked = arr[[0, 2, 3]]
print("picked", picked)

# 创建3x4的二维数组
mat = np.arange(12).reshape(3, 4)
print(mat)
# 整数数组索引 取(0,1)和(2,3)两个坐标
vals = mat[[0, 2], [1, 3]]
print("vals", vals)

# 创建4行3列的二维数组 a
a = np.array(
    [
        [0, 0, 0],
        [10, 10, 10],
        [20, 20, 20],
        [30, 30, 30],
    ]
)
# 创建长度为3的一维数组 b
b = np.array([1, 2, 3])
print("广播相加:\n", a + b)

arr = np.array([1, 2, 3])
# 标量广播，每个元素都乘以10
print("arr*10", arr * 10)

arr = np.array([1, 2, 3, 4, 5])
doubled = arr * 2
print("doubled", doubled)
print("sum:", np.sum(arr))
print("mean:", np.mean(arr))

# 创建0~5 重新改变形状为2行3列
mat = np.arange(6).reshape(2, 3)
print("原始矩阵\n", mat)
# 转置，就是行变列，列变行
print("转置:\n", mat.T)
# 展平为一维(通常会返回视图)
ravel = mat.ravel()
print("ravel", ravel)
# 展平为副本
flatten = mat.flatten()
print("flatten", flatten)
mat[0] = 99
print("ravel", ravel)
print("flatten", flatten)


a = np.array([[1, 2], [3, 4]])
print("a\n", a)
b = np.array([[5, 6], [7, 8]])
print("b\n", b)
# vstack垂直拼接 上下叠放  vertical 垂直的
vstack = np.vstack((a, b))
print("vstack\n", vstack)
# hstack 水平拼接 左右拼接
hstack = np.hstack((a, b))
print("hstack\n", hstack)
# concatenate沿着axis =0连接(等同于vstack)
axis0 = np.concatenate((a, b), axis=0)
print("axis0\n", axis0)
# concatenate沿着axis =1连接(等同于hstack)
axis1 = np.concatenate((a, b), axis=1)
print("axis1\n", axis1)


#
# print(array[1:])
# print(array[1,:])
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print("arr\n", arr)
# 没有逗号，只影响第一个维度(行) 从第1行开始取所有的行2行4列
print("arr[1:]\n", arr[1:])
# 有逗号 分别指定行和列 第1行，所有的列
print("arr[1, :]\n", arr[1, :])

# 创建原数组
arr = np.array([1, 2, 3, 4, 5])
print("arr\n", arr)
# 切片得到视图，与原来的数组共享 内存
view = arr[1:4]
print("view\n", view)
view[0] = 99
print("切片修改后原来的数组\n", arr)


arr2 = np.array([1, 2, 3, 4, 5])
# copy就是创建完全独立的副本
copied = arr2.copy()
copied[0] = 199
print(f"副本修改后，原数组:", arr2)
print(f"副本修改后，副本:", copied)



# 创建浮点数组（用于开方）
arr = np.array([1, 4, 9, 16], dtype=float)
# 逐元素开方 sqrt
print("sqrt:", np.sqrt(arr))
# 逐元素取绝对值 abs
print("abs:", np.abs(np.array([-1, -2, 3])))
# 四舍五入到 1 位小数
print("round:", np.round(np.array([1.2, 2.5, 3.8]), 1))


a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])
# 逐个元素加法
print("a+b", a + b)
# 逐个元素乘法 不是矩阵的乘法
print("a*b", a * b)

u = np.array([[1, 2], [3, 4]])
v = np.array([[5, 6], [7, 8]])
print("点积", u @ v)
print("点积", np.dot(u, v))


u = np.array([[1, 2], [3, 4]])
print("u\n", u)
sum0 = np.sum(u, axis=0)
print("sum0", sum0)
sum1 = np.sum(u, axis=1)
print("sum1", sum1)


# 创建一维分数数组
scores = np.array([85, 90, 78, 92, 88])
print("mean:", np.mean(scores))
print("min:", np.min(scores))
print("max:", np.max(scores))
# 标准差
print("std:", np.std(scores))

data = np.array([[1, 2], [3, 4], [5, 6]])
print(data)
print("列平均值", np.mean(data, axis=0))
print("行平均值", np.mean(data, axis=1))
"""
arr = np.array([30, 10, 50, 20])
# sort返回升序排列后的新数组 sort: [10 20 30 50]
print("sort:", np.sort(arr))
# 返回排序后的索引的位置 argsort: [1 3 0 2]
print("argsort:", np.argsort(arr))
# 创建包含负数的数组
vals = np.array([-2, 5, -1, 8])
# np.where(条件, 满足值, 不满足值) 按条件赋值
# where 是条件 负数替换为0，非负数保留原值
fixed = np.where(vals < 0, 0, vals)
print(fixed)
# np.clip(arr, min, max) 把值截断到指定范围。
clipped = np.clip(np.array([0, 50, 120, 30]), 10, 100)
print("clipped", clipped)
