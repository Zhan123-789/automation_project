"""
题目：变量与数据类型
    定义3个变量：姓名（字符串）、年龄（整数）、是否在学习Python（布尔值），
    用一行代码把他们拼接成一句自我介绍，打印出来
"""
name = input("姓名：") # 用户输入，通过键盘获取字符串
age = int(input("年龄：")) # 用户输入，键盘输入获取字符串，再通过整数类型转换转为整数
answer = input("你是在学Python吗（是/否）：") # 键盘输入获取回答
is_learning_python = answer == "是" #　用户输入“是”时，条件为True
print(f"大家好，我叫{name},今年{age}岁,{'我在学Python' if is_learning_python else '我不在学Python'}") # 拼接，利用三元表达式

