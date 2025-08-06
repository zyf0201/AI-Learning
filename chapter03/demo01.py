import matplotlib.pyplot as plt

# 准备数据
x_values = [1, 2, 3, 4, 5]
y_values = [2, 3, 5, 7, 11] # 一些素数

# 创建图表
plt.plot(x_values, y_values)

# 添加标题和标签
plt.title("简单的折线图")
plt.xlabel("X轴")
plt.ylabel("Y轴")

# 显示图表
plt.show()