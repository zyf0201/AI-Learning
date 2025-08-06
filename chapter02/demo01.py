import numpy as np

list = [1, 2, 3, 4, 5]
a = np.array(list)

print(f"this is a numpy array: {a}")

double_a = a * 2
print(f"array : {double_a}")

# 2. np.arange()：生成等差数组
b = np.arange(0, 10, 2)
print("np.arange:", b)

# 3. np.linspace()：生成等间隔数组
c = np.linspace(0, 1, 5)
print("np.linspace:", c)

# 4. np.zeros() / np.ones()：生成全零/全一数组
d = np.zeros((2, 3))
e = np.ones((2, 3))
print("np.zeros: \n", d)
print("np.ones: \n", e)

# 5. np.shape：查看数组形状
print("shape of d:", d.shape)

# 6. np.reshape()：改变数组形状
f1 = np.arange(6)
print("np.arange(6):", f1)
f2 = np.arange(6).reshape((2, 3))
print("np.reshape: \n", f2)

# 7. np.dtype：查看数据类型
f = np.arange(6).reshape((2, 3))
print("dtype of f:", f.dtype)

# 8. np.sum() / np.mean() / np.std()：求和、均值、标准差
print("f:\n", f)
print("sum:", f.sum())
print("mean:", f.mean())
print("std:", f.std())

# 9. np.max() / np.min() / np.argmax() / np.argmin()：最大、最小及其索引
print("max:", f.max())
print("min:", f.min())
print("argmax:", f.argmax())
print("argmin:", f.argmin())

# 10. np.dot()：矩阵乘法
g = np.array([[1, 2], [3, 4]])
h = np.array([[5, 6], [7, 8]])
print("np.dot:\n", np.dot(g, h))

# 11. np.transpose() 或 .T：转置
print("g:\n", g)
print("transpose:", g.T)

# 12. np.concatenate() / np.vstack() / np.hstack()：数组拼接
i = np.array([1, 2])
j = np.array([3, 4])
print("concatenate:\n", np.concatenate([i, j]))
print("vstack:\n", np.vstack([i, j]))
print("hstack:\n", np.hstack([i, j]))


# 13. np.unique()：去重
k = np.array([1, 2, 2, 3, 3, 3])
print("unique:", np.unique(k))

# 14. np.sort()：排序
l = np.array([3, 1, 2])
print("sort:", np.sort(l))

# 15. np.random.rand() / np.random.randn()：生成随机数组
print("random.rand:\n", np.random.rand(2, 3))
print("random.randn:\n", np.random.randn(2, 3))