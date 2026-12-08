import re
from collections import Counter

# 这个题目需要转换成小写再进行统计，否则统计出来的词频可能就会发生错误。re.findall 返回的结果是list

text = """
Python is great Python is easy Python is fun
We love Python because Python makes life easy
"""

words = re.findall(r"\w+", text.lower())
counter = Counter(words)
print(counter.most_common(3))