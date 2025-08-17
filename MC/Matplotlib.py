import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.pyplot import title, xlabel, ylabel

x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

California = pd.read_csv('california_cities.csv', header = 0)
top10 = California.nlargest(10, "population_total")

fig,((ax1,ax2),(ax3,ax4)) = plt.subplots(2,2, figsize=(100,100))
ax1.plot(top10["city"], top10["population_total"])
ax1.set(title="Phân bố theo thành phố",xlabel="Thành phố",ylabel="Dân số")
ax1.tick_params(axis='x', rotation=45)
# xp = np.linspace(0,10,100)
# yp = np.linspace(0,10,500)
# plt.plot(x,y,color = "green",marker='o') #đường
# plt.bar(x, y, color='green')
# plt.scatter(x, y, color='red')
# print(plt.style.available)
# plt.style.use("seaborn-v0_8-bright")
# plt.plot(x, np.sin(x), color="blue", label="sin(x)")
# plt.plot(x, np.cos(x), color="red", label="cos(x)")

# ffig, ax = plt.subplots(2, 2, figsize=(10, 10))  # tạo 2x2 biểu đồ
# rng  = np.random.RandomState(0)
# xs = rng.random(100)
# ys = rng.random(100)
#
# data = {
#     'Toán' : 10,
#     "Anh": 5,
#     "Hóa":4,
#     "Lý":9,
#     "Sử":7
# }
# # Vẽ từng biểu đồ với marker
# ax[0, 0].plot([1, 2, 3], [1, 4, 9], marker='o')
# ax[0, 0].set_title('Biểu đồ đường')
# ax[0, 0].set_xlabel('X1')
# ax[0, 0].set_ylabel('Y1')
# ax[0, 0].grid(True)
#
# ax[0, 1].scatter(xs,ys)
# ax[0, 1].set_title('Biểu đồ phân tán')
# ax[0, 1].set_xlabel('X2')
# ax[0, 1].set_ylabel('Y2')
# ax[0, 1].grid(True)
#
# ax[1, 0].bar(data.keys(),data.values())
# ax[1, 0].set_title('Biểu đồ cột')
# ax[1, 0].set_xlabel('X3')
# ax[1, 0].set_ylabel('Y3')
#
#
# ax[1, 1].plot([1, 2, 3], [9, 4, 1], marker='o')
# ax[1, 1].set_title('Biểu đồ 4')
# ax[1, 1].set_xlabel('X4')
# ax[1, 1].set_ylabel('Y4')
# ax[1, 1].grid(True)
#
plt.show()
