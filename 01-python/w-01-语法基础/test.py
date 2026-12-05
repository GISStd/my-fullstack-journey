# 基础print语法
print("Hello, World!") 
print("Chenhui Wu")
print("24")

# 变量和运算
ans = (15 + 27) * 3
print(ans // 7)
print(ans % 7)

# 字符串操作
s1 = "Hello"
s2 = '世界'        # 单双引号都行
s3 = """支持
多行"""             # 三引号 = 多行字符串

print(s1 + ", " + s2)        # 拼接
print("ha" * 3)              # haha 重复 3 次 → hahahaha

name = '小明'
score = 95.5

print(f"{name}的成绩是{score}，{'及格' if score >= 60 else '不及格'}") # f-string 格式化输出

# 字符串方法
s = "  Hello Python  "
print(s.strip())          # 'Hello Python'  去首尾空格
print(s.lower())          # 全小写
print(s.upper())          # 全大写
print(s.replace("o","0")) # 替换
print(s.split())          # ['Hello', 'Python']  按空格分割
print("-".join(["a","b","c"]))  # a-b-c  用 - 连接
print("Python".startswith("Py"))# True
print("Python".endswith("on"))  # True
print("Python".find("th"))      # 2  找不到返回 -1
print(len("Python"))            # 6  长度