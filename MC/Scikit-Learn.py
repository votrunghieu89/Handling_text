import pandas as pd
import numpy as np
import seaborn as sb
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, LabelEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier

# Đọc dữ liệu
data = pd.read_csv(r'Data.csv', header=0)

x = data.iloc[:, :-1].values
y = data.iloc[:, -1].values

# Xử lý giá trị thiếu
si = SimpleImputer(missing_values=np.nan, strategy="mean")
x[:, 1:3] = si.fit_transform(x[:, 1:3])

# Mã hóa cột "Country"
ct = ColumnTransformer(transformers=[('encoder', OneHotEncoder(), [0])], remainder="passthrough")
x = ct.fit_transform(x)

# Mã hóa output
le = LabelEncoder()
y = le.fit_transform(y)

# Chia train/test
np.random.seed(42)
X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# Chuẩn hóa dữ liệu (chỉ cột số, bỏ cột one-hot)
sc = StandardScaler()
X_train[:, 3:] = sc.fit_transform(X_train[:, 3:])
X_test[:, 3:] = sc.transform(X_test[:, 3:])

# Tạo model
model = RandomForestClassifier(random_state=42)

# ----- Thêm Cross-validation -----
scores = cross_val_score(model, x, y, cv=5)  # cv=5 nghĩa là 5-fold cross-validation
print("Kết quả cross-validation (5-fold):", scores)
print("Độ chính xác trung bình:", scores.mean())

# Huấn luyện mô hình với train/test
model.fit(X_train, Y_train)

# Nhập dữ liệu mới dự đoán
Country = input("Nhap thanh pho: ")
Age = input("Nhap tuoi: ")
Salary = input("Nhap muc luong: ")

new_data = [[Country, float(Age), float(Salary)]]
new_data_encoded = ct.transform(new_data)
new_data_encoded[:, 3:] = sc.transform(new_data_encoded[:, 3:])

prediction = model.predict(new_data_encoded)
result = le.inverse_transform(prediction)

print("Kết quả dự đoán:", result[0])
