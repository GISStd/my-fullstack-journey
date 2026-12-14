# main.py
import math_utils                       # 写法 1：导入整个模块
print(math_utils.add(1, 2))

import math_utils as mu                 # 写法 2：起别名
print(mu.PI)

from math_utils import add              # 写法 3：导入单个
print(add(3, 4))

from math_utils import *                # 写法 4：全部导入（不推荐）