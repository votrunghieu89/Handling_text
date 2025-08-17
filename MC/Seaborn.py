import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

tips = sns.load_dataset("tips")  # Dataset tiền tip nhà hàng
print(tips["total_bill"].value_counts())

# sns.histplot(data=tips, x="total_bill")
# plt.title("Phân phối hóa đơn")
# plt.show()
#
# sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex")
# plt.title("Tiền tip theo hóa đơn và giới tính")
# plt.show()
#
# sns.barplot(data=tips, x="day", y="total_bill", hue="sex")
# plt.title("Tổng hóa đơn trung bình theo ngày và giới tính")
# plt.show()

# sns.boxplot(data=tips, x="day", y="total_bill", hue="smoker")
# plt.title("Phân phối hóa đơn theo ngày và hút thuốc")
# plt.show()

# corr = tips.corr(numeric_only=True)  # Tính tương quan
# sns.heatmap(corr, annot=True, cmap="coolwarm")
# plt.title("Ma trận tương quan")
# plt.show()

g = sns.FacetGrid(data=tips, col="sex")   # chia theo cột 'sex'
g.map(sns.histplot, "total_bill")       # mỗi biểu đồ là histogram của total_bill

g = sns.FacetGrid(tips, row="smoker", col="time", margin_titles=True)
g.map(sns.scatterplot, "total_bill", "tip",  color="skyblue")
plt.show()
