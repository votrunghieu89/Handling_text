from itertools import count
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def classify(average):
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return  "Khá"
    elif average >=5:
        return "Trung bình"
    else:
        return "Yếu"

student = pd.read_csv('Test.csv',header=0,encoding='latin1')
# FIll đày những trường null
student["Math"] = student["Math"].fillna(round(student["Math"].mean(),1))
student["English"] = student["English"].fillna(round(student["English"].mean(),1))
student["Chemistry"] = student["Chemistry"].fillna(round(student["Chemistry"].mean(),1))
# Điểm trung bình từng hs
student["Average"] =round ((student["Math"] + student["English"] + student["Chemistry"])/3,1)
# Điểm trung bình cả môn
avg_Math = round(student["Math"].mean())
avg_English = round(student["English"].mean())
avg_Chemistry = round(student["Chemistry"].mean())
# Lớp trung bình cao nhất
avg_class = student.groupby("Class")["Average"].mean()

student["Rank"] = student["Average"].apply(classify)
print(student)
# shape[0] axis[0] hàng còn 1 là cột
count_Quite = student.loc[student["Rank"]=="Khá"].shape[0]
count_Excellent = student.loc[student["Rank"]=="Giỏi"].shape[0]
count_Normal = student.loc[student["Rank"]=="Trung bình"].shape[0]
count_Week = student.loc[student["Rank"]=="Yếu"].shape[0]

kha = student[student["Rank"] == "Trung bình"]
pct_male = kha[kha["Gender"]=="Male"].shape[0]
pct_female = kha[kha["Gender"]=="Female"].shape[0]
print(f"Pham tram Nam Tb:{round((pct_male*100)/kha.shape[0])}")
print(f"Pham tram Nu Tb:{round((pct_female*100)/kha.shape[0])}")

min_math = student.loc[student["Math"].idxmin()]
min_english = student.loc[student["English"].idxmin()]
min_chemistry = student.loc[student["Chemistry"].idxmin()]

max_math = student.loc[student["Math"].idxmax()]
max_english = student.loc[student["English"].idxmax()]
max_chemistry = student.loc[student["Chemistry"].idxmax()]


min = [
    {'Name': min_math["Name"],'Subject': "Math","Min":min_math["Math"]},
    {'Name': min_english["Name"], 'Subject': "English", "Min": min_english["English"]},
    {'Name': min_chemistry["Name"], 'Subject': "Chemistry", "Min": min_chemistry["Chemistry"]},
]
max = [
    {'Name': max_math["Name"],'Subject': "Math","Min":max_math["Math"]},
    {'Name': max_english["Name"], 'Subject': "English", "Min": max_english["English"]},
    {'Name': max_chemistry["Name"], 'Subject': "Chemistry", "Min": max_chemistry["Chemistry"]},
]

minRP = pd.DataFrame(min)
maxRp = pd.DataFrame(max)


newAvg = {
    "Math":avg_Math,
    "English":avg_English,
    "Chemistry":avg_Chemistry,

}

countRank = {
    "Giỏi" : count_Excellent,
    "Khá" : count_Quite,
    "Trung bình": count_Normal,
    "Yếu": count_Week
}
count = pd.DataFrame(countRank.items(), columns=["Rank","Numbers"])
# print(count)
avg = pd.DataFrame(newAvg.items(), columns=["Subject", "Average"])
# print(avg)
# print(student)

scores = student[["Math", "English", "Chemistry"]]
scores_long = scores.melt(var_name="Subject", value_name="Score")

# Vẽ boxplot
plt.figure(figsize=(8, 6))
sns.boxplot(x="Subject", y="Score", data=scores_long, palette="Set2")

plt.title("Phân bố điểm theo từng môn học")
plt.xlabel("Môn học")
plt.ylabel("Điểm")
plt.grid(True, axis='y', linestyle='--', alpha=0.5)
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(data=count, x="Rank", y="Numbers", palette="pastel")

plt.title("Số học sinh theo học lực")
plt.xlabel("Học lực")
plt.ylabel("Số lượng học sinh")
plt.grid(True, axis='y', linestyle='--', alpha=0.4)
for i, row in count.iterrows():
    plt.text(i, row["Numbers"] + 0.5, str(row["Numbers"]), ha='center')
plt.show()
# Dữ liệu
labels = count["Rank"]
sizes = count["Numbers"]

# Vẽ biểu đồ tròn
plt.figure(figsize=(6,6))
plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90, colors=plt.cm.Pastel1.colors)
plt.title("Tỷ lệ học sinh theo học lực")
plt.axis("equal")  # Đảm bảo hình tròn

plt.show()