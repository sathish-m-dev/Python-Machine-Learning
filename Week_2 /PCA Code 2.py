import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

np.random.seed(42)
n = 100000
data = pd.DataFrame({
    "pH": np.random.uniform(6, 9, n),
    "Hardness": np.random.uniform(100, 300, n),
    "Solids": np.random.uniform(5000, 30000, n),
    "Chloramines": np.random.uniform(3, 12, n),
    "Sulfate": np.random.uniform(200, 450, n),
    "Conductivity": np.random.uniform(200, 600, n),
    "OrganicCarbon": np.random.uniform(5, 20, n),
    "Trihalomethanes": np.random.uniform(30, 100, n),
    "Turbidity": np.random.uniform(1, 7, n),
    "Calcium": np.random.uniform(20, 100, n),
    "Magnesium": np.random.uniform(10, 80, n),
    "Sodium": np.random.uniform(10, 100, n)
})


data.to_csv("water_data_1lakh.csv", index=False)
print("Dataset Created Successfully!")

dataset = pd.read_csv("water_data_1lakh.csv")

print("\nFirst 5 Rows:")
print(dataset.head())

print("\nOriginal Dataset Shape:")
print(dataset.shape)

X = dataset.values


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)


print("\nPCA Output:")
print(X_pca[:10])
print("\nOriginal Shape:", X.shape)
print("Reduced Shape:", X_pca.shape)
print("\nExplained Variance Ratio:")
print(pca.explained_variance_ratio_)
print("\nTotal Explained Variance:")
print(sum(pca.explained_variance_ratio_))


plt.figure(figsize=(8, 5))

plt.scatter(X_pca[:, 0], X_pca[:, 1], s=2)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")

plt.title("PCA - Water Quality Dataset")

plt.grid()
plt.show()
