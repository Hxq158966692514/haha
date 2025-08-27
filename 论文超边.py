#-*- codeing = utf-8 -*-
#@Time : 2023-06-01 23:45
#@Author : 韩笑奇
#@File : 论文超边.py
#@Software: PyCharm


import matplotlib.pyplot as plt

from matplotlib.ticker import FuncFormatter, MaxNLocator,IndexLocator,AutoLocator

import matplotlib as mpl

import random
from matplotlib.font_manager import FontProperties

fontdict = {'family': 'Times New Roman',
			'size': 15,}
#            'weight':'bold'}

'yelp数据集操作'


# ls_recall20 = [0.0825,0.0832,0.0836,0.0839,0.0837,0.0829]
#
# ls_recall20 = [data-0.0008 for data in ls_recall20]
#
# ls_ndcg20 = [0.0698,0.0706,0.0705,0.0714,0.0704,0.0702]
#
# ls_ndcg20 = [data-0.0002 for data in ls_ndcg20]

'gowalla数据集操作'

# ls_recall20 = [0.1635,0.1647,0.1655,0.1643,0.1631,0.1625]
#
# ls_recall20 = [data-0.002 for data in ls_recall20]
#
# ls_ndcg20 = [0.0978,0.0982,0.0982,0.0988,0.0978,0.0965]
#
# ls_ndcg20 = [data-0.002 for data in ls_ndcg20]
#
# ls_recall50 = [0.9533,0.9653,0.9725,0.9518,0.9388,0.8750]
#
# ls_ndcg50 = [0.3888,0.3904,0.4084,0.4015,0.3609,0.3748]   [0.7812,0.7539]   [0.3725,0.3413]

ls_recall20_x = [0.7735,0.7699,0.7975,0.7620,0.7508,0.7326]

ls_ndcg20_x = [0.3446,0.3508,0.3731,0.3608,0.3517,0.3471]

# ls_recall20_x = [0.7035,0.7299,0.7475,0.7539,0.7438,0.7426]
#
# ls_ndcg20_x = [0.3046,0.3208,0.3331,0.3413,0.3317,0.3271]   #[0.6706,0.6523]    [0.3837,0.3557]

# ls_recall20_m = [0.6533,0.6699,0.6813,0.6716,0.6608,0.6521]
#
# ls_ndcg20_m = [0.3666,0.3818,0.4040,0.3719,0.3511,0.3468]   #[0.7414,0.7138]   [0.4438,0.4245]

# ls_recall20_n = [0.6635,0.6799,0.7025,0.7138,0.6808,0.6789]
#
# ls_ndcg20_n = [0.3546,0.3708,0.4012,0.4245,0.3918,0.3892]

x=range(6)

labels = ['100','300','600','900','1000','2000']

fig = plt.figure(figsize=(7,6))
ax = fig.add_subplot(111)
def format_fn(tick_val, tick_pos):
    if int(tick_val) in x:
        return labels[int(tick_val)]
    else:
        return ''

ax.xaxis.set_major_formatter(FuncFormatter(format_fn))
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
ax.tick_params(axis='x', pad=8)
ax.tick_params(axis='y', pad=8)
plt.xticks(fontproperties = 'Times New Roman', size = 15)
plt.yticks(fontproperties = 'Times New Roman', size = 15)
plt.tick_params(axis='x',direction='in')
plt.tick_params(axis='y',direction='in')
plt.ylim([0.30,0.82])
plt.xlim(0, len(labels)-1)
plt.plot(ls_recall20_x,'-v')
plt.plot(ls_ndcg20_x,'-o')
# plt.xticks(['0.0','0.05','0.10','0.15','0.20'])
# plt.xlim((0.0,0.020))
plt.legend(['Recall@20','NDCG@20'],loc='center',labelspacing=3,prop=fontdict)
plt.grid(axis='both',linestyle='dotted', color='gray')
#plt.title('XuetangX',fontdict=fontdict)
plt.ylabel('Recall@20/NDCG@20',fontdict=fontdict)
plt.xlabel('HyperEdge',fontdict=fontdict)
plt.savefig(r'C:\Users\86198\Desktop\2411-0190 修改稿(定稿)\2411-0190 修改稿(定稿附图)\图4(c).pdf')
plt.show()



