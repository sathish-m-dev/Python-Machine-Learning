import numpy as np

A = np.array([[2, 1],
              [1, 2]])

A_inv = np.linalg.inv(A)

print("Original Matrix:")
print(A)

print("Inverse Matrix:")
print(A_inv)



Output: 
Original Matrix:
[[2 1]
 [1 2]]

Inverse Matrix:
[[ 0.66666667 -0.33333333]
 [-0.33333333  0.66666667]]
