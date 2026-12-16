import pandas as pd

data = pd.read_csv("student.txt", sep=r"\s+")

print(data)

import matplotlib.pyplot as plt

plt.bar(data['Name'], data['Mark'])

plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()
