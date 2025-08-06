import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# 可以设置多个字体，matplotlib 会自动选择第一个可用的：
plt.rcParams['font.sans-serif'] = ['PingFang SC', 'Heiti SC', 'STHeiti', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 使用上一课的数据
data = {
    'name': ['Nancy', 'Michael', '小米'],
    'math scores': [90, 78, 85],
    'english scores': [88, 92, 76]
}
grades_df = pd.DataFrame(data)

# 使用Seaborn创建条形图
sns.barplot(x='name', y='math scores', data=grades_df)

# 添加标题
plt.title("students' Math Scores")

# 显示图表
plt.show()

