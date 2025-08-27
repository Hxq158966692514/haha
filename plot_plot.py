#-*- codeing = utf-8 -*-
#@Time : 2023-05-03 13:01
#@Author : 韩笑奇
#@File : plot_plot.py
#@Software: PyCharm


import matplotlib.pyplot as plt



ls_my = [0.0719,0.0624,0.0560,0.0554,0.0551,0.0541]

ls_or = [0.0587,0.0513,0.0470,0.0454,0.0452,0.0446]

x = range(6)

#plt.plot(x,ls_my,color='r',linestyle='--',label='my')

plt.plot(x,ls_or,color='g',label='hccf')

plt.show()


print(max(ls_my)-min(ls_my))

print(max(ls_or)-min(ls_or))



print("-----------------------------------------------------")

ls_my_ndcg40 = [0.1382,0.120,0.1070,0.1057,0.10547,0.1056]

ls_or_ndcg40 = [0.1156,0.09836,0.09073,0.08792,0.08779,0.08757]

ls_or_lightgcl = [0.1292,0.12086,0.11099,0.09699,0.09259,0.08999]

x_ndcg40 = range(6)

plt.plot(x_ndcg40,ls_my_ndcg40,color='r',linestyle='--',label='my')

plt.plot(x_ndcg40,ls_or_ndcg40,color='g',label='hccf')

plt.plot(x_ndcg40,ls_or_lightgcl,color='b',linestyle='-.',label='hccf')

plt.show()


print(max(ls_my_ndcg40)-min(ls_my_ndcg40))

print(max(ls_or_ndcg40)-min(ls_or_ndcg40))




# 利用sgl进行计算的结果

ls_or_sgl = [0.0848,0.0742,0.0708,0.0687,0.0672]

ls_or_sgl_fore = [0.0848,0.0732,0.0644,0.0641,0.0642,0.0637]

ls_lightgcn = [0.064,0.059,0.054,0.05,0.047]

ls_hccf = [0.06978,0.064,0.059,0.05297,0.04893]

ls_mf = [0.07064,0.06700,0.0570,0.0520,0.04576]


x_sgl = range(5)

x_sgl_fore = range(6)

plt.plot(x_sgl,ls_or_sgl,color='y',linestyle='--',label='my')

plt.plot(x_sgl_fore,ls_or_sgl_fore,color='g',linestyle='-.',label='my')

plt.plot(x_sgl,ls_lightgcn,color='b',linestyle='-',label='my')

plt.plot(x_sgl,ls_hccf,color='r',linestyle='-.',label='my')

plt.plot(x_sgl,ls_mf,color='b',linestyle='-.',label='my')

plt.show()

print(max(ls_or_sgl)-min(ls_or_sgl))






