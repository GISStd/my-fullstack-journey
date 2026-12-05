# 开始游戏前生成1-100的随机整数，猜中就结束，统计猜测次数

import random
target = random.randint(1,100) # 目标值
count = 0 # 计数
while True:
    guess = int(input("猜 1-100："))
    count += 1
    if guess > target:
        print("大了")
    elif guess < target:
        print("小了")
    else:
        print(f"恭喜你猜中了，答案是{target}，总共用了{count}次")
        break
