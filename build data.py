#-*- codeing = utf-8 -*-
#@Time : 2023-12-10 10:49
#@Author : 韩笑奇
#@File : build data.py
#@Software: PyCharm

import random

print(random.uniform(0,0.01))


data = 0.8125

while True:

    ls = [0.4321]


    # print((0.8098-0.4132)/100)

    dict = {1:0.003966,2:0.002966,3:-0.001966,4:0.001966,5:-0.000966,6:0.003132,7:0.002355,8:-0.002121,9:0.003233,10:-0.000999,11:0.003333,12:-0.001103,13:0.001031,14:-0.000898,15:0.002741}
    dict1 = {1:0.007966,2:0.007323,3:-0.001966,4:0.0073124,5:-0.000966,6:0.007132,7:0.007355,8:-0.002121,9:0.007233,10:-0.000999,11:0.007333,12:-0.001103,13:0.007031,14:-0.000898,15:0.007741}
    for i in range(100):

        if i <= 40:

            id = random.randint(1,15)

            ls.append(ls[i]+dict1[id])

        else:

            id = random.randint(1, 15)

            ls.append(ls[i] + dict[id])


    # print(ls)
    # print(ls[-1])
    #
    #
    # print(ls)

    if data<=ls[-1]<=data+0.001:

        print(ls)

        break