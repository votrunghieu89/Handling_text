import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
X, y_true = make_blobs(n_samples=500, centers=5, cluster_std=0.60, random_state=0)

# Vẽ dữ liệu
plt.scatter(X[:, 0], X[:, 1], s=50)
plt.title("Dữ liệu chưa phân cụm")
plt.show()

# KMeans với 3 cụm
kmeans = KMeans(n_clusters=5, random_state=0) # chọn centroids
kmeans.fit(X)
y_kmeans = kmeans.predict(X)
print(kmeans.cluster_centers_)
# # Vẽ kết quả phân cụm
plt.scatter(X[:, 0], X[:, 1], c=y_kmeans, s=50, cmap='viridis')

# Vẽ tâm cụm
centers = kmeans.cluster_centers_
plt.scatter(centers[:, 0], centers[:, 1], c='red', s=200, alpha=0.75, marker='X')
plt.title("Kết quả phân cụm bằng KMeans")
plt.show()
