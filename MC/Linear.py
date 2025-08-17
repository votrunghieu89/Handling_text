import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Dữ liệu giả lập: diện tích (m²) và giá nhà (triệu VNĐ)
area = np.array([30, 50, 70, 90, 110, 130]).reshape(-1, 1)
price = np.array([500, 800, 1000, 1300, 1500, 1700])

# Tạo mô hình
model = LinearRegression()

# Huấn luyện mô hình
model.fit(area, price)

# Dự đoán
area_predict = np.array([[100]])  # nhà 100 m²
predicted_price = model.predict(area_predict)

print(f"Giá dự đoán cho nhà 100m² là: {predicted_price[0]:.2f} triệu VNĐ")

# Vẽ đồ thị
plt.scatter(area, price, color='blue', label='Dữ liệu thực tế')
plt.plot(area, model.predict(area), color='red', label='Hồi quy tuyến tính')
plt.xlabel("Diện tích (m²)")
plt.ylabel("Giá nhà (triệu VNĐ)")
plt.legend()
plt.title("Linear Regression: Dự đoán giá nhà")
plt.show()
