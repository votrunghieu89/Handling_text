import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer # Điên gt thiếu
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix, classification_report, accuracy_score
from sklearn.preprocessing import OneHotEncoder # Mã hoa
from sklearn.compose import ColumnTransformer# Mã hoa
from sklearn.preprocessing  import LabelEncoder# Mã hoa
from sklearn.model_selection import train_test_split # chia train và tesst
from sklearn.preprocessing import StandardScaler # chuẩn hóa
from sklearn.ensemble import RandomForestClassifier
def checkSmoke(row):
    if(row['Smoking_Status'] == 'Non-Smoker'):
        return 'No'
    else:
        return 'Yes'

Dataset = pd.read_csv("hypertension_dataset.csv", header=0)

bins = [0, 18, 30, 45, 60, 100]
labels = ['<18', '18-30', '31-45', '46-60', '60+']

Dataset['Age_Group'] = pd.cut(Dataset['Age'], bins=bins, labels=labels)
fig,((ax1,ax2),(ax3,ax4)) = plt.subplots(2,2, figsize=(100,100))

sns.countplot(data=Dataset, x='Age_Group', hue='Has_Hypertension', ax=ax1)
ax1.set_title("Phân bố tăng huyết áp theo nhóm tuổi")

sns.countplot(data=Dataset, x='Smoking_Status', hue='Has_Hypertension', ax=ax2)
ax2.set_title("Phân bố tăng huyết áp theo nhóm hút thuốc")

sns.countplot(data=Dataset, x='Family_History', hue='Has_Hypertension', ax=ax3)
ax3.set_title("Phân bố tăng huyết áp theo nhóm lịch sử nền")

sns.countplot(data=Dataset, x='Exercise_Level', hue='Has_Hypertension', ax=ax4)
ax4.set_title("Phân bố tăng huyết áp theo thể dục")


plt.show()

Dataset['Medication'] = Dataset['Medication'].fillna('Unknown')
input_data =  Dataset.iloc[:,:10].values
output_data = Dataset.iloc[:,-1].values

le3 = LabelEncoder()
le6 = LabelEncoder()
le7 = LabelEncoder()
le8 = LabelEncoder()
le9 = LabelEncoder()
le_output = LabelEncoder()
input_data[:,3] = le3.fit_transform(input_data[:,3])
input_data[:,6] = le6.fit_transform(input_data[:,6])
input_data[:,7] = le7.fit_transform(input_data[:,7])
input_data[:,8] = le8.fit_transform(input_data[:,8])
input_data[:,9] = le9.fit_transform(input_data[:,9])
output_data = le_output.fit_transform(output_data )
# print("Số lượng nhãn cột 3:", len(le9.classes_))
# print("Danh sách nhãn:", le9.classes_)
input_data_train,input_data_test, output_data_train, output_data_test = train_test_split(input_data,output_data, test_size=0.1,)
sc1 = StandardScaler()
input_data_train[:, :3] = sc1.fit_transform(input_data_train[:, :3])
input_data_test[:, :3] = sc1.transform(input_data_test[:, :3])

# Cột 4–5: chuẩn hóa riêng
sc2 = StandardScaler()
input_data_train[:, 4:6] = sc2.fit_transform(input_data_train[:, 4:6])
input_data_test[:, 4:6] = sc2.transform(input_data_test[:, 4:6])

model = RandomForestClassifier()
model.fit(input_data_train,output_data_train)
# train_pred = model.predict(input_data_train)
test_pred = model.predict(input_data_test)

print(classification_report(output_data_test,test_pred))

# # Tính độ chính xác
# train_acc = accuracy_score(output_data_train, train_pred)
# test_acc = accuracy_score(output_data_test, test_pred)
#
# print("Độ chính xác trên tập huấn luyện (train):", round(train_acc * 100, 2), "%")
# print("Độ chính xác trên tập kiểm tra (test):", round(test_acc * 100, 2), "%")

# age = 56
# Salt_Intake = 10.9
# Stress_Score = 6
# BP_History = 'Normal'
# Sleep_Duration = 7.8
# BMI = 17.8
# Medication = 'ACE Inhibitor'
# Family_History = 'No'
# Exercise_Level = 'Low'
# Smoking_Status = 'Non-Smoker'
#
# BP_History = le3.transform([BP_History])[0]
# Medication = le6.transform([Medication])[0]
# Family_History = le7.transform([Family_History])[0]
# Exercise_Level = le8.transform([Exercise_Level])[0]
# Smoking_Status = le9.transform([Smoking_Status])[0]
#
# # Tạo input
# x_input = np.array([[age, Salt_Intake, Stress_Score, BP_History, Sleep_Duration, BMI,
#                      Medication, Family_History, Exercise_Level, Smoking_Status]])
#
# # Chuẩn hóa các cột giống lúc train
# x_input[:, :3] = sc1.transform(x_input[:, :3])     # Age, Salt_Intake, Stress_Score
# x_input[:, 4:6] = sc2.transform(x_input[:, 4:6])
#
# # Kết quả
# y_pred = model.predict(x_input)
# y_pred_label = le_output.inverse_transform(y_pred)
# print("Kết quả dự đoán:", y_pred_label[0])
# print("Các nhãn của biến Has_Hypertension:", le_output.classes_)

#
# Giai đoạn	Thuật toán cần học	Thời điểm học
# Cơ bản	Linear, Logistic, Decision Tree, Random Forest	✅ bạn đã học rồi
# Trung cấp	KNN, Naive Bayes, SVM	👉 học tiếp
# Nâng cao	XGBoost, LightGBM, Ensemble	➕ sau trung cấp
# Cao cấp	Deep Learning (CNN, RNN, Transformer...)	🔥 sau cùng