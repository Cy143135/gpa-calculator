
from ipywidgets import interact_manual, fixed
import numpy as np

grades_dict = {"3": [], "2": [], "1": []}

# 4.0 GPA 計算
def GPA_4_0(x):
    if x >= 93: g = 4.0
    elif 90 <= x <= 92: g = 3.7
    elif 87 <= x <= 89: g = 3.3
    elif 83 <= x <= 86: g = 3.0
    elif 80 <= x <= 82: g = 2.7
    elif 77 <= x <= 79: g = 2.3
    elif 73 <= x <= 76: g = 2.0
    elif 70 <= x <= 72: g = 1.7
    elif 67 <= x <= 69: g = 1.3
    elif 65 <= x <= 66: g = 1.0
    else: g = 0.0
    return g

# 4.3 GPA 計算

# 下拉選單選 GPA 版本

# 依權重輸入
grades_dict = {"3": [], "2": [], "1": []}
devide = 0
for weight in ["3","2","1"]:
    n = int(input(f"請輸入權重 {weight} 的課程數量: "))
    for i in range(n):
        score = int(input(f"請輸入第 {i+1} 門課程的分數: "))
        gpa = GPA_4_0(score) 
        grades_dict[weight].append(gpa)
    weight = int(weight)
    devide += weight*n

print("最終紀錄的 dictionary：")
print(grades_dict)

result = 0
for i in grades_dict.keys():
    for j in grades_dict[i]:
        j = float(j)
        result += int(i)*j
GPA = result/devide
print(f"總成績加權:{GPA:.2f}")

