#-*- codeing = utf-8 -*-
#@Time : 2023-05-21 18:26
#@Author : 韩笑奇
#@File : 热力图new.py
#@Software: PyCharm

import matplotlib.pyplot as plt

import pandas as pd

import seaborn as sns
import matplotlib as mpl
mpl.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams['font.sans-serif'] = ['FangSong']
mpl.rcParams['axes.unicode_minus'] = False

data = [[931,10,36,3,5,4,7,2,1,1],
[14,946,7,2,3,8,9,2,2,7],
[39,18,886,1,28,2,21,2,0,3],
[1,2,0,969,1,10,9,0,0,8],
[2,3,11,4,924,13,11,0,23,9],
[2,8,1,10,4,951,14,0,2,8],
[2,6,17,7,12,14,938,1,0,3],
[2,2,3,0,1,5,0,980,1,6],
[1,1,2,0,34,5,2,0,950,5],
[0,3,2,4,8,7,1,12,2,961]]

train = pd.DataFrame(data,index=['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐'],columns=['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐'])

corrmat = train.corr()
f,ax = plt.subplots(figsize=(12,9))
ax.set_xticklabels(corrmat,rotation='horizontal')
sns.heatmap(data=corrmat,linewidths=0.3,linecolor='grey',annot=True,square=True,vmin=0,vmax=1000,cmap='RdBu_r',center=300)
label_y = ax.get_yticklabels()
plt.setp(label_y , rotation = 360)
label_x = ax.get_xticklabels()
plt.setp(label_x , rotation = 90)

plt.show()
