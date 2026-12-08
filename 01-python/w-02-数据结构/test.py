# 列表

# 1.创建与索引
fruits = ["苹果", "香蕉", "橘子"]
print(fruits[0])    # 苹果   下标从 0 开始
print(fruits[-1])   # 橘子   倒数第一
print(len(fruits))  # 3      长度

# 2.切片
nums = [10, 20, 30, 40, 50]
print(nums[1:4])   # 切片
print(nums[::-1])  # 反转

# 3.增删改查
fruits = ["苹果", "香蕉"]

fruits.append("橘子")
fruits.insert(1, "葡萄")
fruits.extend(["梨", "桃"])
print(fruits)

fruits.remove("香蕉")
last = fruits.pop()
del fruits[0]
print(fruits)

fruits[0] = "西瓜"

print("西瓜" in fruits)
print(fruits.index("梨"))
print(fruits.count("梨"))


# 列表推导式

# 一般写法
squares = []
for i in range(1, 6):
    squares.append(i * i)

# 推导式写法
squares = [i * i for i in range(1, 6)]
print(squares)

# 还可以带筛选
evens = [i for i in range(20) if i % 2 == 0]
print(evens)

# 双层循环
pairs = [(x, y) for x in [1, 2] for y in [3, 4]]
print(pairs)

# 练习题
nums = [3, 1, 4, 1, 5, 9, 2, 6]
# 仅保留偶数
nums1 = [i for i in nums if i % 2 == 0]
print(nums1)
# 所有数平方
nums2 = [i * i for i in nums]
print(nums2)


# 元组 tuple
point = (3, 4)
print(point[0], point[1])  # 3 4

# point[0] = 10   # ❌ 报错 TypeError

# 解包（很常用！）
x, y = point
print(x, y)        # 3 4

# 一行交换两个变量
a, b = 1, 2
a, b = b, a
print(a, b)        # 2 1

# namedtuple：给位置起名字
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3,4)
print(p.x, p.y)

# 字典 dict
person = {"name": "李雷", "age": 18, "city": "北京"}

print(person["name"])              # 李雷
person["age"] = 19                 # 修改
person["job"] = "学生"             # 新增
del person["city"]                 # 删除

print("name" in person)            # True

# 安全查找 get/setdefault
score = {"小明":90}
# print(score["小红"])  # KeyError: '小红'
print(score.get("小红"))  # get获取不存在时返回None
print(score.get("小红", 0))  # 默认值设置，获取不存在时返回默认值0

# setdefault 设置默认值
score.setdefault("小红", 60)
print(score)

person = {"name":"李雷", "age":18}

for key in person:
    print(key)

for key, value in person.items():
    print(key, "=", value)

print(list(person.keys()))
print(list(person.values()))

# 字典推导式
nums = [1, 2, 3, 4]
square_map = {n: n * n for n in nums}
print(square_map)

# 词频统计
from collections import defaultdict
sentences = "the quick brown fox jumps over the lazy dog the end"
ans_dict = defaultdict(int)
freq = {}

list_sentences = sentences.split()

for word in list_sentences:
    ans_dict[word] += 1
    freq[word] = freq.get(word, 0) + 1
print(ans_dict)
print(freq)

# 集合 Set
nums = [1, 1, 2, 3, 3, 4]
unique = set(nums)
print(unique)       # {1, 2, 3, 4}

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)        # 并集 {1, 2, 3, 4, 5, 6}
print(a & b)        # 交集 {3, 4}
print(a - b)        # 差集 {1, 2}
print(a ^ b)        # 对称差 {1, 2, 5, 6}

# 增删
a.add(10)
a.discard(1)        # 不存在不报错
a.remove(2)         # 不存在会报错

# 不可变集合
fs = frozenset([1, 2, 3])
# fs.add(4)   # ❌ 不能改
# 可以作为 dict 的键、放进 set 里

# 字符串高级：正则re
import re

text = "我的电话是 13800138000，他的电话是 13912345678"
phones = re.findall(r"1[3-9]\d{9}", text)  # 这里是这样看的，1 代表第一位是1 [3-9] 代表第2位是3-9中的一个数。 \d{9} 代表后续还有9位数字
print(phones)   # ['13800138000', '13912345678']

# 常用元字符
# \d  数字  \w 字母数字下划线  \s 空白
# .   任意字符
# +   1 个或多个   *  0 个或多个   ? 0 或 1
# {n} 恰好 n 个    {n,m} n 到 m 个

# 替换
print(re.sub(r"\d", "*", "abc123"))   # abc***

# 可变对象和不可变对象

# 不可变：改了 = 创建新对象
a = "hello"
print(id(a))     # 比如 4400000000
a = a + " world"
print(id(a))     # id 变了！其实是新对象

# 可变：原地修改，id 不变
lst = [1, 2, 3]
print(id(lst))   # 比如 4500000000
lst.append(4)
print(id(lst))   # 还是 4500000000

# 坑！默认参数是可变对象
def add(item, target=[]):     # ❌ 危险
    target.append(item)
    return target

print(add(1))   # [1]
print(add(2))   # [1, 2]  — 共享了同一个列表！