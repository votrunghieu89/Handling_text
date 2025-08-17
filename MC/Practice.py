import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer # Điên gt thiếu
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix, classification_report, accuracy_score
from sklearn.preprocessing import OneHotEncoder # Mã hoa
from sklearn.compose import ColumnTransformer# Mã hoa
from sklearn.preprocessing  import LabelEncoder# Mã hoa
from sklearn.model_selection import train_test_split # chia train và tesst
from sklearn.preprocessing import StandardScaler # chuẩn hóa
from sklearn.ensemble import RandomForestClassifier # Huaans luyện mô hình
def convert_result(row):
    if(row["Home_Team"] == row['Actual_Winner']):
        return 'Home_Win'
    elif (row["Away_Team"] == row['Actual_Winner']):
        return 'Away_Win'
    else:
        return 'Draw'
Sport = pd.read_csv("sports_betting_predictive_analysis.csv", header = 0)
Sport['Result_Match'] = Sport.apply(convert_result, axis=1)
print(Sport['Result_Match'].value_counts())
# print(Sport.isna().sum())
x=Sport.iloc[:,2:8]
y=Sport.iloc[:,-1]

# # làm đày dữ liệu nan
si = SimpleImputer(missing_values=np.nan, strategy= "mean")
si.fit(x.iloc[:,3:7])
x.iloc[:,3:7] = si.transform(x.iloc[:,3:7])
# print(x.isna().sum())

# Mã hóa input
ctf = ColumnTransformer(transformers=[('encoder',OneHotEncoder(sparse_output=False),['Sport', 'Home_Team', 'Away_Team'])], remainder= "passthrough")
x=ctf.fit_transform(x)

# Mã hóa output
lbl = LabelEncoder()
y= lbl.fit_transform(y)

# setup dữ liệu để train
X_train,X_test, Y_train, Y_test = train_test_split(x,y, test_size=0.1,)
# Chuẩn hóa dự liệu
sc =  StandardScaler()
X_train[:,3:] = sc.fit_transform(X_train[:,3:])
X_test[:,3:] = sc.transform(X_test[:,3:])


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train,Y_train)
y_pred = model.predict(X_test)

# Kết quả
print("Dự đoán:", y_pred)
print("Thực tế :", list(Y_test))
print("Độ chính xác:", accuracy_score(Y_test, y_pred))








