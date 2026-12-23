import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
iris = load_iris()

X = iris.data
y = iris.target

print("Dataset:")
print(X)

print("Dataset Shape:", X.shape)
scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)

print("PCA Output:")
print(X_pca)

print("Explained Variance:")
print(pca.explained_variance_ratio_)
plt.scatter(X_pca[:,0], X_pca[:,1], c=y)

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA - Iris Dataset")

plt.show()
