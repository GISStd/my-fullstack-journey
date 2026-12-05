# bmi = weight / (height ** 2)

height = float(input("请输入身高（米）："))
weight = float(input("请输入体重（公斤）："))

bmi = weight / (height ** 2)

# 判断标准

if bmi < 18.5:
    level = '偏瘦'
elif bmi < 24:
    level = '正常'
elif bmi < 28:
    level = '超重'
else:
    level = '肥胖'

print(f"你的bmi是{bmi:.2f}，属于{level}")