#-*- codeing = utf-8 -*-
#@Time : 2023-05-12 23:13
#@Author : 韩笑奇
#@File : 超边param.py
#@Software: PyCharm

import matplotlib.pyplot as plt

from matplotlib.pyplot import MultipleLocator


# y = [0.08233,0.08238,0.08326,0.08391,0.08488,0.08529,0.08473,0.08366,0.08527,0.08489,0.08412,0.08491,0.08464,0.08433,0.08462,0.08433,0.08397]
#
# x = [50,100,300,400,500,600,700,900,1000,1100,1200,1500,2000,2500,3000,3500,5000]

# y = [0.0825,0.0824,0.0823,0.0831,0.0833,0.0833,0.0832,0.0828,0.0838,0.0832,0.0829,0.0831,0.0836,0.0827]
#
# x = [50,100,300,400,450,500,600,700,1000,1200,1500,2000,3000,5000]

# 所有边都加上

y=[0.08252,0.08324,0.08366,0.08397,0.08372,0.08298]

x=[50,100,300,500,700,1000]

y1 = [0.16355,0.16473,0.16553,0.16439,0.16312,0.16215]

x1 = [50,100,300,500,700,1000]

print(len(x))

print(len(y))

print(x==y)

plt.plot(x,y,'y',linestyle='-')
plt.plot(x1,y1,'r',linestyle='-.')
y_major_locator = MultipleLocator(0.005)

ax = plt.gca()

ax.yaxis.set_major_locator(y_major_locator)

plt.ylim(0.07,0.2)

plt.show()


# import matplotlib.pyplot as plt
# from matplotlib.pyplot import MultipleLocator
#
# # 从pyplot导入MultipleLocator类，这个类用于设置刻度间隔
#
# x_values = list(range(11))
# y_values = [x ** 2*0.001 for x in x_values]
# plt.plot(x_values, y_values, c='green')
# plt.title('Squares', fontsize=24)
# plt.tick_params(axis='both', which='major', labelsize=14)
# plt.xlabel('Numbers', fontsize=14)
# plt.ylabel('Squares', fontsize=14)
# x_major_locator = MultipleLocator(1)
# # 把x轴的刻度间隔设置为1，并存在变量里
# y_major_locator = MultipleLocator(10)
# # 把y轴的刻度间隔设置为10，并存在变量里
# ax = plt.gca()
# # ax为两条坐标轴的实例
# ax.xaxis.set_major_locator(x_major_locator)
# # 把x轴的主刻度设置为1的倍数
# ax.yaxis.set_major_locator(y_major_locator)
# # 把y轴的主刻度设置为10的倍数
# plt.xlim(-0.5, 11)
# # 把x轴的刻度范围设置为-0.5到11，因为0.5不满一个刻度间隔，所以数字不会显示出来，但是能看到一点空白
# plt.ylim(-5, 110)
# # 把y轴的刻度范围设置为-5到110，同理，-5不会标出来，但是能看到一点空白
# plt.show()




