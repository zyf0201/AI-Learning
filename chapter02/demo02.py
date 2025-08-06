# 导入pandas库，并给它一个简称'pd'
import pandas as pd

# 创建一个字典来存放我们的数据
# 字典的键（key）将成为列名
data = {
    '学生姓名': ['小明', '小红', '小刚'],
    '数学成绩': [90, 78, 85],
    '英语成绩': [88, 92, 76]
}

# 使用这个字典创建一个DataFrame
grades_df = pd.DataFrame(data)

# 打印整个DataFrame看看
print("这是一个Pandas DataFrame:")
print(grades_df)

# 你可以轻松地只选择某一列
math_grades = grades_df['数学成绩']
print("\n只看数学成绩:")
print(math_grades)