#-*- codeing = utf-8 -*-
#@Time : 2023-06-02 9:01
#@Author : 韩笑奇
#@File : 超边参数绘图.py
#@Software: PyCharm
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
			'size': 15,
            'weight':'bold',
            #'style':'italic'
            }


# 'yelp数据集超边参数操作'


# # # ls_recall20 = [0.0839,0.0822,0.0837,0.0837,0.0846,0.0848,0.0838,0.0813,0.0804,0.0815]
# # #
# # # ls_ndcg20 = [0.0714,0.0692,0.0709,0.0708,0.0715,0.0719,0.0707,0.0685,0.0674,0.0684]
# #
# # ls_recall20_ye = [0.0738,0.0772,0.0848,0.0861]   # or value 0.0848
# #
# ls_recall20_ye_bili = [-13,-9,0,1.5]
# #
# # 'gowalla数据集超边比例操作'
# #
# # # ls_recall20 = [0.1643,0.1637,0.1639,0.1646,0.1634,0.1625,0.1613,0.1589,0.1593,0.1622]
# # #
# # # ls_ndcg20 = [0.0988,0.0980,0.0976,0.0975,0.0975,0.0974,0.0967,0.0942,0.0959,0.0969]
# # # ls_recall20_gow = [0.1552,0.1551,0.1625,0.1693]    # 0.1625
# #
# ls_recall20_gow_bili = [-4.5,-4.6,0,4.2]
# #
# #
# # 'amazon数据集超标比例操作'
# #
# # # ls_recall20_ama = [0.0618,0.0660,0.0707,0.0738]   # 0.0707
# #
# ls_recall20_ama_bili = [-12.6,-6.7,0,4.4]
# #
# # 'ml10m数据集超边比例操作'
# #
# ls_recall20_ml_bili = [-11,-0.5,0,4.7]


# # '接下来是进行ndcg的操作'
# #
# # ls_ndcg20_ye = [0.0616,0.0656,0.0719,0.0721]  #0.0719
# #
# ls_ndcg20_ye_bili = [-14.3,-8.7,0,0.3]
#
# # ls_ndcg20_gow = [0.0933,0.0932,0.0971,0.1003]  #0.0971
#
# ls_ndcg20_gow_bili = [-3.9,-4,0,3.3]
#
# ls_ndcg20_amazon = [0.0460,0.0496,0.0528,0.0551] #0.0528
#
# ls_ndcg20_amazon_bili = [-12.8,-6,0,4.4]
#
# ls_ndcg20_ml10_bili = [-11.5,-0.7,0,4.7]


'接下来进行向量嵌入维度的设置'

# ls_recall20_ye =[0.0718,0.0807,0.0842,0.0860,0.0872,0.0880]  # 0.0849
#
# ls_recall20_ye_bili = [-15.4,-5,-0.8,0,1.3,2.7,3.6]
#
#
# ls_recall20_gow = [0.1184,0.1463,0.1602,0.1699,0.1734,0.1783]   # 0.1625
#
# ls_recall20_gow_bili = [-27,-10,-1.4,0,4.5,6.7,9.7]
#
# ls_recall20_amaz_bili = [-30,-16,-5,0,3,5,8]
#
# ls_recall20_ml10_bili = [-16,-9,-3,0,2,3,6]



# ls_recall20_ye_bili = [-13.4,-3,-0.5,0,2.3,4.7,5.6]
#
# ls_recall20_gow_bili = [-23,-8,-2.4,0,3.5,7.7,8.7]
#
# ls_recall20_amaz_bili = [-32,-18,-3,0,6,9,11]


# '接下来是ndcg20的数据统计操作'
#
# ls_ndcg20_ye = [0.0604,0.0687,0.0710,0.0721,0.0733,0.0745]    # 0.0720
#
# ls_ndcg20_ye_bili = [-16.1,-4.6,-1.3,0,0.13,1.8,3.5]
#
# ls_ndcg20_gow = [0.0697,0.0876,0.0959,0.1013,0.1044,0.1071]   # 0.0971
#
# ls_ndcg20_gow_bili = [-28.2,-9.8,-1.2,0,4.3,7.5,10.2]
#
# ls_ndcg20_amaz_bili = [-30,-13,-6,0,3,5,11]
#
# ls_ndcg20_ml10_bili = [-18,-5,-0.3,0,1,2.5,8]



ls_ndcg20_ye_bili = [-15.1,-6.6,-4.3,0,2.13,3.8,5.5]

ls_ndcg20_gow_bili = [-26.2,-5.8,-0.2,0,6.3,8.5,12.2]

ls_ndcg20_amaz_bili = [-36,-17,-9,0,3,6,9]

x=range(7)
#labels = ['0','1','2','3']
labels = ['30','60','90','128','256','512','1024']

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
plt.plot(ls_ndcg20_ye_bili,'-v',)
plt.plot(ls_ndcg20_gow_bili,'-o')
plt.plot(ls_ndcg20_amaz_bili,'-^')
# plt.plot(ls_recall20_ml10_bili,'-*')
# plt.xticks(['0.0','0.05','0.10','0.15','0.20'])
# plt.xlim((0.0,0.020))
plt.legend(['XuetangX','MOOCCube','CNPC'],loc='lower right',labelspacing=2,prop=fontdict)
plt.grid(axis='both',linestyle='dotted', color='gray')
# plt.title('Gowalla')
plt.ylabel('Decrease of NDCG@20(%)',fontdict=fontdict)
plt.xlabel('Number of Latent Factors ${d}$',fontdict=fontdict)
plt.savefig(r'C:\Users\86198\Desktop\毕业大论文\大论文\pictures\chaobian_ndcg.png')
plt.show()

'''
Number of Graph Iterations L
Number of Latent Factors d
'''