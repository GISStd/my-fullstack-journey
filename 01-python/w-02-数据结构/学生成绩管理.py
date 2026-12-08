# 学生成绩管理，计算平均分和排序，最终打印

students = []  # 每个元素是 dict
def add_student(name, math, en):
    students.append({"name": name, "math": math, "en": en})

add_student("小明", 90, 85)
add_student("小红", 78, 92)
add_student("小刚", 65, 70)

# 平均分
for s in students:
    s["avg"] = (s["math"] + s["en"]) / 2

# 按平均分排序
students.sort(key=lambda s: s["avg"], reverse=True)

for s in students:
    print(f"{s['name']:>4} 数学{s['math']} 英语{s['en']} 平均{s['avg']}")