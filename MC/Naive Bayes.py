import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB # thuật toán naive bayes
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# B1: Đọc dữ liệu
Dataset = pd.read_csv(r'E:\Python\MC\spam.csv', encoding='latin1')

# B2: Chọn 2 cột cần thiết
x = Dataset.iloc[:, 1]     # Nội dung email
y = Dataset.iloc[:, 0]     # Nhãn (spam/ham)

# B3: Encode nhãn thành số (ham = 0, spam = 1)
lb = LabelEncoder()
y = lb.fit_transform(y)

# B4: Chuyển văn bản thành vector TF-IDF
vectorizer = TfidfVectorizer(stop_words='english')  # loại bỏ stop words
X = vectorizer.fit_transform(x)

# B5: Tách train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# B6: Huấn luyện với Naive Bayes
model = MultinomialNB()
model.fit(X_train, y_train)

# B7: Dự đoán
y_pred = model.predict(X_test)

# B8: Kết quả
print("=== Classification Report ===")
print(classification_report(y_test, y_pred, target_names=lb.classes_))

print("\n=== Confusion Matrix ===")
print(confusion_matrix(y_test, y_pred))

print("\nAccuracy:", accuracy_score(y_test, y_pred))

# #TF-IDF Vectorizer	Text (dài, văn bản tự do)	Khi xử lý cột dạng văn bản như mô tả, bình luận, tin nhắn, v.v.
# Count Vectorizer	Text (đơn giản)	Tương tự TF-IDF nhưng dùng tần suất từ trực tiếp
# Word2Vec, GloVe	Text nâng cao (văn bản lớn)	Khi muốn biểu diễn ngữ nghĩa của từ, học embedding dựa trên ngữ cảnh
