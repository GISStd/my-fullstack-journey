# 函数定义与调用
def greet(name):              # def 定义，name 是参数
    return f"你好，{name}"     # return 把结果"端出来"

msg = greet("小明")            # 调用
print(msg)                    # 你好，小明

def is_even(n):
    if n % 2 == 0:
        return True
    return False

print(is_even(2))

# 参数的四种形式
def order(name, size="中杯", *toppings, **options):
    print(f"{name} 一杯 {size}")
    print("加料：", toppings)
    print("配置：", options)

order("拿铁")
# 拿铁 一杯 中杯
# 加料：()
# 配置：{}

order("美式", "大杯", "糖浆", "冰块", sugar="少", milk="燕麦")
# 美式 一杯 大杯
# 加料：('糖浆', '冰块')
# 配置：{'sugar': '少', 'milk': '燕麦'}


def power(base, exp):
    return base ** exp

print(power(2, 10))          # 1024
print(power(exp=10, base=2)) # 1024  通过名字传参，顺序无所谓

# 作用域 LEGB规则（先找Local 再找Enclosing 再找Global 再找社区Bulit-in）
x = "global"

def outer():
    x = "outer"
    def inner():
        # x = "inner"        # 取消注释会变 inner
        print(x)             # 找不到 inner，往上找 outer
    inner()
outer()                     # outer

# 修改全局：
count = 0
def incr():
    global count
    count += 1
incr()
print(count)                # 1

# lambda 匿名函数
square = lambda x: x * x
print(square(5))    # 25

# 常和 sort/map/filter 配合
nums = [(1,2),(3,1),(2,5)]
nums.sort(key=lambda t: t[1])
print(nums)         # [(3,1),(1,2),(2,5)]

# 高阶函数：map/filter/reduce
nums = [1, 2, 3, 4, 5]

# map：对每个元素做处理
print(list(map(lambda x: x*x, nums)))   # [1, 4, 9, 16, 25]

# filter：过滤
print(list(filter(lambda x: x%2==0, nums)))   # [2, 4]

# reduce：累计
from functools import reduce
print(reduce(lambda a, b: a+b, nums))   # 15

# 但很多时候列表推导式更易读：
print([x*x for x in nums])
print([x for x in nums if x%2==0])

# 写注释 docstring
def divide(a, b):
    """两数相除。

    Args:
        a: 被除数
        b: 除数（不能为 0）

    Returns:
        商，类型 float
    """
    return a / b

print(divide.__doc__)
help(divide)   # 生成帮助文档

# 文件IO
# 写
# hello.txt 的路径是根目录
with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n第二行\n")

# 读
with open("hello.txt", "r", encoding="utf-8") as f:
    content = f.read()           # 读全部
print(content)

# 按行读（推荐，省内存）
with open("hello.txt", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())

# Pathlib 路径处理
from pathlib import Path

p = Path("data") / "users.txt"       # 跨平台拼接
print(p)                             # data/users.txt

p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("hello", encoding="utf-8")
print(p.read_text(encoding="utf-8")) # hello

print(p.exists(), p.is_file(), p.suffix, p.stem)
# True True .txt users

# 遍历目录
for f in Path("01-python\\w-03-函数与模块").glob("*.py"):
    print(f.name, f.stat().st_size)

# json序列化和反序列化
import json

data = {"name": "李雷", "age": 18, "skills": ["py", "js"]}

# 对象 → 字符串
text = json.dumps(data, ensure_ascii=False, indent=2)
print(text)

# 字符串 → 对象
back = json.loads(text)
print(back["skills"][0])      # py

# 直接和文件打交道
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with open("user.json", encoding="utf-8") as f:
    obj = json.load(f)
print(obj)

