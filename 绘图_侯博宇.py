#-*- codeing = utf-8 -*-
#@Time : 2023-05-21 16:53
#@Author : 韩笑奇
#@File : 绘图_侯博宇.py
#@Software: PyCharm


import matplotlib.pyplot as plt
import matplotlib as mpl

def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        plt.text(rect.get_x()+rect.get_width()/2.-0.08, 1.01*height, '%.2f' % float(height), size=10, family="Times new roman")


mpl.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
mpl.rcParams['axes.unicode_minus'] = False

x=['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐']


#y=[0.9338,0.9465,0.9018,0.9690,0.9149,0.9421,0.9324,0.9805,0.9591,0.9557]


dpcnn_precision = [0.9604,0.9719,0.9310,0.9783,0.9576,0.9760,0.9691,0.9939,0.9818,0.9755]

dpcnn_recall = [0.9450,0.9700,0.9450,0.9940,0.9490,0.9750,0.9720,0.9810,0.9700,0.9940]

dpcnn_f1score = [0.9526,0.9710,0.9380,0.9861,0.9533,0.9755,0.9705,0.9874,0.9759,0.9846]




cm = plt.bar(x,dpcnn_f1score,width=0.5,color='g')
autolabel(cm)
plt.title('模型f1-score值')
plt.show()



# import matplotlib
# import matplotlib.pyplot as plt
# import numpy as np
# import matplotlib as mpl
#
# mpl.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
# mpl.rcParams['axes.unicode_minus'] = False
#
# labels = ['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐']
# precision_means = [0.9366, 0.9469, 0.9181, 0.9690, 0.9059,0.9333,0.9269,0.9810,0.9684,0.9505]
# recall_means = [0.9310,0.9460,0.8860,0.9690,0.9240,0.9510,0.9380,0.9800,0.9500,0.9610]
# f1_score = [0.9338,0.9465,0.9018,0.9690,0.9149,0.9421,0.9324,0.9805,0.9591,0.9557]
#
# x = np.arange(len(labels))  # the label locations
# width = 0.35  # the width of the bars
#
# fig, ax = plt.subplots()
# rects1 = ax.bar(x - 3*width/3,precision_means, width, label='precision')
# rects2 = ax.bar(x + width/3, recall_means, width, label='recall')
# rects3 = ax.bar(x + 3*width/3, f1_score, width, label='f-score')
#
# # Add some text for labels, title and custom x-axis tick labels, etc.
# ax.set_ylabel('百分比')
# ax.set_title('模型评估柱状图')
# ax.set_xticks(x)
# ax.set_xticklabels(labels)
# ax.legend()
#
#
# def autolabel(rects):
#     """Attach a text label above each bar in *rects*, displaying its height."""
#     for rect in rects:
#         height = rect.get_height()
#         ax.annotate('{}'.format(height),
#                     xy=(rect.get_x() + rect.get_width() / 3, height),
#                     xytext=(0, 3),  # 3 points vertical offset
#                     textcoords="offset points",
#                     ha='center', va='bottom')
#
#
# autolabel(rects1)
# autolabel(rects2)
# autolabel(rects3)
#
# plt.show()





