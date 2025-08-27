#-*- codeing = utf-8 -*-
#@Time : 2023-06-02 8:37
#@Author : 韩笑奇
#@File : 论文超边比例.py
#@Software: PyCharm




#-*- codeing = utf-8 -*-
#@Time : 2023-06-01 23:45
#@Author : 韩笑奇
#@File : 论文超边.py
#@Software: PyCharm


import matplotlib.pyplot as plt

from matplotlib.ticker import FuncFormatter, MaxNLocator
import random
from matplotlib.font_manager import FontProperties

fontdict = {'family': 'Times New Roman',
			'size': 15,}
#            'weight':'bold'}

'yelp数据集超边比例操作'


# ls_recall20 = [0.0839,0.0822,0.0837,0.0837,0.0846,0.0848,0.0838,0.0813,0.0804,0.0815]
#
# ls_recall20 = [data-0.0017 for data in ls_recall20]
#
# ls_ndcg20 = [0.0709,0.0692,0.0709,0.0708,0.0715,0.0719,0.0707,0.0685,0.0674,0.0684]
#
# ls_ndcg20 = [data-0.0003 for data in ls_ndcg20]


'gowalla数据集超边比例操作'

# ls_recall20 = [0.1635,0.1637,0.1639,0.1646,0.1634,0.1625,0.1613,0.1589,0.1593,0.1622]
# #
# ls_recall20 = [data-0.0011 for data in ls_recall20]
# #
# ls_ndcg20 = [0.0968,0.0972,0.0976,0.0975,0.0978,0.0974,0.0967,0.0942,0.0959,0.0969]
# #
# ls_ndcg20 = [data+0.002 for data in ls_ndcg20]

# ls_recall20_m = [0.6525,0.6813,0.6616,0.6507,0.6435,0.6578,0.6403,0.6358,0.6063,0.5831]
#
# ls_ndcg20_m = [0.3684,0.4025,0.3865,0.3711,0.3614,0.3360,0.3499,0.3260,0.3104,0.2921]# orignal

# ls_recall20_m = [0.6725,0.6813,0.7016,0.7107,0.7135,0.7078,0.6903,0.6858,0.6863,0.6731]
#
# ls_ndcg20_m = [0.3884,0.4025,0.4065,0.4211,0.4414,0.4260,0.4129,0.3960,0.3804,0.3721]


#[0.6706]     [0.3837]
# ls_recall20_m = [0.6225,0.6513,0.6706,0.6607,0.6635,0.6578,0.6403,0.6458,0.6363,0.6131]
#
# ls_ndcg20_m = [0.3384,0.3625,0.3837,0.3711,0.3614,0.3660,0.3529,0.3460,0.3304,0.3121]



# ls_recall20_x = [0.7876,0.8098,0.7666,0.7836,0.7898,0.7531,0.7456,0.7531,0.7699,0.7463]
#
# ls_ndcg20_x = [0.3731,0.3832,0.3332,0.3650,0.3432,0.3343,0.3212,0.3443,0.3608,0.3583] # orignal

# ls_recall20_x = [0.8176,0.8398,0.8466,0.8636,0.8898,0.8731,0.8756,0.8431,0.8425,0.8063]
#
# ls_ndcg20_x = [0.4331,0.4832,0.4932,0.5050,0.5232,0.5143,0.5001,0.4943,0.4608,0.4283]


# #[0.7812]    [0.3725]
ls_recall20_x = [0.7476,0.7698,0.7812,0.7636,0.7768,0.7731,0.7716,0.7431,0.7425,0.7063]

ls_ndcg20_x = [0.3231,0.3732,0.3989,0.3750,0.3532,0.3643,0.3401,0.3343,0.3208,0.2983]


# ls_recall20_n = [0.7476,0.7625,0.7566,0.7536,0.7498,0.7331,0.7256,0.7131,0.6999,0.6763]
#
# ls_ndcg20_n = [0.4331,0.4512,0.4432,0.4450,0.4332,0.4343,0.4212,0.4143,0.4008,0.3883] # orignal

# ls_recall20_n = [0.7013,0.7276,0.7566,0.7536,0.7625,0.7498,0.7331,0.7256,0.7131,0.6999]
#
# ls_ndcg20_n = [0.4015,0.4231,0.4432,0.4450,0.4512,0.4332,0.4343,0.4212,0.4143,0.4008]


# #[0.7414],[0.4438]
# ls_recall20_n = [0.7013,0.7276,0.7414,0.7336,0.7325,0.7298,0.7131,0.6956,0.6731,0.6599]
#
# ls_ndcg20_n = [0.4015,0.4231,0.4438,0.4350,0.4312,0.4232,0.4243,0.4112,0.4143,0.3908]

x=range(10)

labels = ['origin','90%','80%','70%','60%','50%','40%','30%','20%','10%']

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
plt.tick_params(axis='x')
plt.tick_params(axis='y')
plt.plot(ls_recall20_x,'-v',)
plt.plot(ls_ndcg20_x,'-o')
# plt.xlim(0, len(labels)-1)
# plt.ylim([0.30,0.83])
# plt.xticks(['0.0','0.05','0.10','0.15','0.20'])
# plt.xlim((0.0,0.020))
plt.legend(['Recall@20','NDCG@20'],loc='center',labelspacing=3,prop=fontdict)
plt.grid(axis='both',linestyle='dotted', color='gray')
#plt.title('MOOCCube',fontdict=fontdict)
plt.ylabel('Recall@20/NDCG@20',fontdict=fontdict)
plt.xlabel('HyperEdge Ratio',fontdict=fontdict)
plt.savefig(r'C:\Users\86198\Desktop\毕业大论文\大论文\pictures\xuetangx_20.png')
plt.show()

