#-*- codeing = utf-8 -*-
#@Time : 2023-05-21 17:50
#@Author : 韩笑奇
#@File : 侯博宇_绘制热力图.py
#@Software: PyCharm

import matplotlib.pyplot as plt

import pandas as pd

import seaborn as sns
import matplotlib as mpl
mpl.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文字体
mpl.rcParams['axes.unicode_minus'] = False

sns.set(font_scale=1.5)


data = [[945,6,34,2,2,5,3,1,1,1],
[5,970,13,1,0,5,5,0,0,1],
[29,6,945,0,13,0,7,0,0,0],
[0,0,0,994,1,3,1,0,0,1],
[2,1,17,5,949,3,5,0,16,2],
[1,4,0,9,3,975,4,1,0,3],
[2,8,4,3,3,5,972,2,0,1],
[0,2,0,1,0,1,2,981,0,13],
[0,0,2,1,19,1,3,1,970,3],
[0,1,0,0,1,1,1,1,1,994]]

df = pd.DataFrame(data,index=['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐'],columns=['财经','房地产','股票','教育','科学','社会','政治','体育','游戏','娱乐'])

print(df)
corrmat = df.index
f,ax = plt.subplots(figsize=(6,6))
ax.set_xticklabels(corrmat,rotation='horizontal',fontproperties="SimHei")
ax.set_yticklabels(corrmat,rotation='horizontal',fontproperties="SimHei")
sns.heatmap(data=df,linewidths=0.3,linecolor='grey',annot=True,fmt='d',square=True,vmin=0,vmax=1000,cmap='RdBu_r',center=300)
label_y = ax.get_yticklabels()
plt.setp(label_y , rotation = 360)
label_x = ax.get_xticklabels()
plt.setp(label_x , rotation = 90)
plt.title('Bert+Dpcnn分类情况热力图',fontproperties="SimHei")
plt.show()


