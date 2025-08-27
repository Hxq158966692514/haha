#-*- codeing = utf-8 -*-
#@Time : 2023-09-30 23:25
#@Author : 韩笑奇
#@File : time_test.py
#@Software: PyCharm

import time

from datetime import timedelta

start = time.time()

for i in range(100000000):
    continue

end = time.time()


print(timedelta(seconds=(end-start)))

print(end-start)

