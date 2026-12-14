# score_app/analyzer.py
# 求每个科目的平均分
def average(students, subject):
    return sum([s[subject] for s in students]) / len(students)