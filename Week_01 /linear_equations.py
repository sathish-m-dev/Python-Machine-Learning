import numpy as np

# Coefficient matrix
A = np.array([[2, 1],
              [1, 2]])

# Constant matrix
B = np.array([5, 4])

# Solve linear equations
X = np.linalg.solve(A, B)

# Display the result
print("Solution:")
print(X)


Output:
Solution:
[2. 1.]

