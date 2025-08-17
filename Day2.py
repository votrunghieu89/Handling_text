import pandas as pd
from faker import Faker
import  numpy as np
import matplotlib.pyplot as ppl
import  seaborn as  sb

def Classify(Average):
    if(Average>=8):
        return "Giỏi"
    elif((Average>=6.5) & (Average<=7.9)):
        return "Khá"
    elif ((Average>=5) & (Average<=6.4)):
        return "Trung bình"
    else:
        return "Yếu"
Students = pd.read_csv('Day2.csv', header = 0)

Students["Average"] = Students[["Math","English","Chemistry","Physics","Biology"]].mean(axis=1)
Students["Classify"]  = Students["Average"].apply(Classify)

AverageList = Students["Average"]
Average_School = round(np.average(AverageList),1)
HighestStudent = Students.loc[Students["Average"].idxmax()]
LowestStudent = Students.loc[Students["Average"].idxmin()]
AverageMath = Students["Math"].mean()
AverageEnglish = Students["English"].mean()
AverageChemistry = Students["Chemistry"].mean()
AveragePhysics =  Students["Physics"].mean()
AverageBiology  = Students["Biology"].mean()

dataAverage = {
    "Math" : AverageMath,
    "English" : AverageEnglish,
    "Chemistry" : AverageChemistry,
    "Physics" : AveragePhysics,
    "Biology" : AverageBiology
}
dataBo = {
    "Math" : Students["Math"],
    "English" : Students["English"],
    "Chemistry" : Students["Chemistry"],
    "Physics" : Students["Physics"],
    "Biology" : Students["Biology"],
    "Gender": Students["Gender"]
}
print(dataAverage)
# ppl.bar(dataAverage.keys(),dataAverage.values(), color = "blue")
# ppl.title = "Bar"
# ppl.ylabel("Average")
# ppl.xlabel("Subjects")
# for subject, avg in dataAverage.items():
#     ppl.text(subject, avg + 0.1, str(round(avg, 1)), ha='center', va='bottom', fontsize=10, color='black')
#
# ppl.ylim(0, max(dataAverage.values()) + 1)  # Để không bị cắt mất text trên đầu
# ppl.show()
df_bo = pd.DataFrame(dataBo)


df_melted = df_bo.melt(id_vars="Gender", var_name="Subject", value_name="Score")
print(df_melted)
# Vẽ boxplot
# ppl.figure(figsize=(10, 6))
# sb.boxplot(data=df_melted, x="Subject", y="Score", hue="Gender", palette="Set2")

# ppl.xlabel("Subject")
# ppl.ylabel("Score")
# ppl.legend(title="Gender")
# ppl.tight_layout()
# ppl.show()

countGioi = Students.loc[Students["Classify"] == "Giỏi"].shape[0]
countKha = Students.loc[Students["Classify"] == "Khá"].shape[0]
countTrungBinh = Students.loc[Students["Classify"] == "Trung bình"].shape[0]
countYeu = Students.loc[Students["Classify"] == "Yếu"].shape[0]
countClassify = {
    'Giỏi' : countGioi,
    'Khá': countKha,
    'Trung bình' : countTrungBinh,
    'Yếu': countYeu
}
# sb.barplot(data = countClassify, x = countClassify.keys(), y = countClassify.values())
# ppl.show()

g = sb.FacetGrid(data = Students, col="Gender")
g.map(sb.scatterplot, "Math", "Physics")
g.set_axis_labels("Điểm Toán (Math)", "Điểm Lý (Physics)")
# ppl.show()
