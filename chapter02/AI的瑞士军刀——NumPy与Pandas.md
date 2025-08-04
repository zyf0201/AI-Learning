# 第二课：AI的瑞士军刀——NumPy与Pandas

在第一课中，我们学会了 Python 的基础语法。现在，我们将学习如何使用“库”（Libraries）来增强 Python 的能力。库就像是预先制作好的工具箱，里面有专家们写好的高效代码，我们直接拿来用就行了。

**NumPy 和 Pandas 就是 AI 数据处理领域最重要的两个工具箱。**

---

## 1. NumPy：为数学计算而生

想象一下，你有一个包含一千个数字的列表，你想让每个数字都乘以 2。使用基础的 Python，你可能需要写一个循环来逐个处理。

而 NumPy 可以让你用一行代码就完成这个操作，而且速度快得多！

### a. 核心概念：NumPy 数组 (Array)

NumPy 的核心是它的多维数组对象（`ndarray`）。它看起来像一个 Python 列表，但功能更强大，计算效率极高。

```python
# 首先，我们需要导入 numpy 库，并给它一个简称 'np'
import numpy as np

# 创建一个基础的 Python 列表
python_list = [1, 2, 3, 4, 5]

# 将 Python 列表转换为 NumPy 数组
numpy_array = np.array(python_list)

# 看看它的样子
print(f"这是一个NumPy数组: {numpy_array}")

# 对整个数组进行数学运算
doubled_array = numpy_array * 2
print(f"所有元素乘以2后: {doubled_array}")
```

> **为什么重要？**  
> AI 中的所有数据，无论是图片像素、文本词向量还是模型权重，最终都会被表示为数字数组。NumPy 是高效处理这些数组的基础。

---

## 2. Pandas：你的数据管家

如果说 NumPy 擅长处理纯数字，那么 Pandas 则擅长处理带有标签的、结构化的数据，就像一张 Excel 表格。

### a. 核心概念：数据框 (DataFrame)

Pandas 最核心的数据结构是 DataFrame。你可以把它想象成一个电子表格，有行有列，并且每一列都有一个名字（列标签）。

```python
# 导入 pandas 库，并给它一个简称 'pd'
import pandas as pd

# 创建一个字典来存放我们的数据
# 字典的键（key）将成为列名
data = {
    '学生姓名': ['小明', '小红', '小刚'],
    '数学成绩': [90, 78, 85],
    '英语成绩': [88, 92, 76]
}

# 使用这个字典创建一个 DataFrame
grades_df = pd.DataFrame(data)

# 打印整个 DataFrame 看看
print("这是一个Pandas DataFrame:")
print(grades_df)

# 你可以轻松地只选择某一列
math_grades = grades_df['数学成绩']
print("\n只看数学成绩:")
print(math_grades)
```

> **为什么重要？**  
> 在真实世界中，AI 项目的数据几乎都是以表格形式存在的（比如用户信息、产品销售记录等）。Pandas 是加载、清洗、分析和操作这些数据的首选工具。

---

## 3. 动手时间：结合使用

现在，让我们把 NumPy 和 Pandas 结合起来。

**你的任务：**

1. 假设我们有一些产品的原始价格，我们想计算打八折后的价格，并将结果都存放在一个漂亮的表格里。
2. 运行代码：将下面的代码复制到在线 Python 环境中（如 Google Colab）。
3. 理解逻辑：看看我们是如何先用 NumPy 进行计算，然后用 Pandas 来组织和展示数据的。
4. 尝试修改：
   - 在 `product_data` 字典里增加一列，比如“库存数量”，看看 DataFrame 会发生什么变化。
   - 修改折扣率，比如改成七五折（0.75），看看打折后的价格如何变化。

```python
import numpy as np
import pandas as pd

# 1. 假设我们有一组产品价格，存放在 NumPy 数组中
original_prices = np.array([120, 250, 88, 155, 300])
print(f"原始价格 (NumPy数组): {original_prices}")

# 2. 使用 NumPy 进行批量计算，打八折
discounted_prices = original_prices * 0.8
print(f"打折后价格 (NumPy数组): {discounted_prices}")

# 3. 使用 Pandas 创建一个 DataFrame 来清晰地展示数据
product_data = {
    '产品ID': ['A01', 'A02', 'A03', 'A04', 'A05'],
    '原始价格': original_prices,
    '折扣价': discounted_prices
}

product_df = pd.DataFrame(product_data)

print("\n最终的产品价格表 (Pandas DataFrame):")
print(product_df)
```

你已经迈出了数据处理的关键一步！现在你拥有了两个强大的工具。请务必亲手完成“动手时间”的任务，感受一下它们的威力。

---

当你准备好后，告诉我。我们的下一课将是更有趣的——**数据可视化**，也就是把这些枯燥的数字变成直观的图表！