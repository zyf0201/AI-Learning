import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 设置中文字体，以防图表中的中文显示为方框
# (注意：在不同的在线环境中，设置字体的方法可能不同，
# 如果中文显示有问题，可以暂时使用英文字符)
# 可以设置多个字体，matplotlib 会自动选择第一个可用的：
plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'STHeiti', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False # 解决保存图像时负号'-'显示为方块的问题


# 1. 沿用上一课的数据
original_prices = np.array([120, 250, 88, 155, 300])
discounted_prices = original_prices * 0.8
product_ids = ['A01', 'A02', 'A03', 'A04', 'A05']

product_df = pd.DataFrame({
    '产品ID': product_ids,
    '原始价格': original_prices,
    '折扣价': discounted_prices
})

# 2. 为了方便绘图，我们需要对数据进行一些转换
# 我们使用pd.melt将宽表变成长表
"""
将数据从宽表转换为长表，是一种叫做“数据整理”（Data Tidying）的规范化操作。
它让我们的数据结构变得更适合机器（尤其是统计和绘图工具）读取和分析，
从而让我们能用一行代码就实现复杂的分组可视化。
"""
df_melted = pd.melt(product_df, id_vars=['产品ID'], value_vars=['原始价格', '折扣价'],
                    var_name='价格类型', value_name='价格')

print(product_df)
print(df_melted)

# 3. 使用Seaborn和Matplotlib进行绘图
plt.figure(figsize=(10, 6)) # 设置画布大小
sns.barplot(x='产品ID', y='价格', hue='价格类型', data=df_melted)

plt.title('产品价格对比图', fontsize=16)
plt.xlabel('产品ID', fontsize=12)
plt.ylabel('价格', fontsize=12)
plt.legend(title='价格类型')

plt.show()
