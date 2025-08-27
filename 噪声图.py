#-*- codeing = utf-8 -*-
#@Time : 2023-06-01 20:43
#@Author : 韩笑奇
#@File : 噪声图.py
#@Software: PyCharm

import matplotlib.pyplot as plt

from matplotlib.ticker import FuncFormatter, MaxNLocator
import random
from matplotlib.font_manager import FontProperties

fontdict = {'family': 'Times New Roman',
			'size': 15,
            'weight':'bold'}

'yelp   recall@20'

# ls_mrcf = [0.831,0.746,0.712,0.668,0.664]
#
# ls_hccf = [0.697,0.643,0.589,0.534,0.485]
#
# ls_lightgcn = [0.482,0.433,0.389,0.345,0.301]
#
# ls_mf = [0.7064,0.6700,0.570,0.520,0.4576]


# ls_mrcf = [0.7910,0.7732,0.7611,0.7512,0.7501]
#
# ls_hccf = [0.7512,0.7333,0.7109,0.694,0.6655]
#
# ls_lightgcn = [0.6818,0.663,0.649,0.635,0.6181]
#
# ls_mf = [0.7064,0.6700,0.570,0.520,0.4576]


'yelp  ndcg@20'

# ls_mrcf = [0.0712,0.0634,0.0611,0.0567,0.0558]
#
# ls_hccf = [0.0587,0.0521,0.0485,0.0456,0.0425]
#
# ls_lightgcn = [0.0409,0.0373,0.0321,0.0271,0.0225]

# ls_mrcf = [0.5528,0.5325,0.5217,0.5167,0.5145]
#
# ls_hccf = [0.5039,0.4721,0.4585,0.4456,0.4225]
#
# ls_lightgcn = [0.4142,0.403,0.3817,0.3634,0.3416]

ls_mrcf = [0.4118-0.03,0.4008-0.03,0.3812-0.03,0.3708-0.03,0.3702-0.03]

ls_hccf = [0.3612-0.0447,0.3503-0.0447,0.3316-0.0447,0.3045-0.0447,0.2816-0.0447]

ls_lightgcn = [0.325-0.0201,0.308-0.0201,0.2917-0.0201,0.2617-0.0201,0.231-0.0201]

x = range(5)
labels = ['0%','5%','10%','15%','20%']
fig = plt.figure(figsize=(7,6))
ax = fig.add_subplot(111)
def format_fn(tick_val, tick_pos):
    if int(tick_val) in x:
        return labels[int(tick_val)]
    else:
        return ''

ax.xaxis.set_major_formatter(FuncFormatter(format_fn))
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
plt.xticks(fontproperties = 'Times New Roman', size = 15)
plt.yticks(fontproperties = 'Times New Roman', size = 15)
plt.plot(ls_lightgcn,'-v',)
plt.plot(ls_hccf,'-o')
plt.plot(ls_mrcf,'-s')
# plt.xticks(['0.0','0.05','0.10','0.15','0.20'])
# plt.xlim((0.0,0.020))
#plt.legend(['LightGCN','HCCF','DRHCF'],prop=fontdict)
plt.legend(['XSimGCL','HHCoR','SHD-CRRM'],prop=fontdict)
plt.grid(axis='both',linestyle='dotted', color='gray')
plt.title('MOOCCube',fontdict=fontdict)
plt.ylabel('NDCG@20',fontdict=fontdict)
plt.xlabel('Noise Ratio',fontdict=fontdict)
plt.savefig(r'C:\Users\86198\Desktop\毕业大论文\大论文\pictures\no1_MOOCCube_ndcg20.png')
plt.show()



# # -*- coding: utf-8 -*-
#
# import matplotlib.pyplot as plt    #引入matplotlib的pyplot子库，用于画简单的2D图
# from matplotlib.ticker import FuncFormatter, MaxNLocator
# import random
# from matplotlib.font_manager import FontProperties
#
# x= range(10)
#
# y= [random.randint(0,20) for _ in range(10)]
#
# fig = plt.figure(figsize=(8,6))
# ax = fig.add_subplot(111)              #建立对象
#
# labels = ['a','b','cc','d','e','f','g','h','*%$','20']
#
#
# def format_fn(tick_val, tick_pos):
#     if int(tick_val) in x:
#         return labels[int(tick_val)]
#     else:
#         return ''
#
# ax.xaxis.set_major_formatter(FuncFormatter(format_fn))
# ax.xaxis.set_major_locator(MaxNLocator(integer=True))
# #可指定计算机内的任意字体，size为字体大小
# font1 = FontProperties(fname=r"c:\windows\fonts\simsun.ttc",size=20)
# plt.title(u"标题",fontproperties=font1)
# plt.xlabel(u"x轴",fontproperties=font1)
# plt.ylabel(u"Y轴",fontproperties=font1)
#
# plt.plot(x,y,'o-',label=u"线条")    #画图
# ax.legend(prop=font1, loc="upper right")
# plt.show()
# plt.savefig("temp.png")
#
