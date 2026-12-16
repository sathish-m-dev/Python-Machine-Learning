import pandas as pd

data = pd.read_csv("student.csv", sep=r"\s+")

print(data)

import matplotlib.pyplot as plt

plt.bar(data['Name'], data['Mark'])

plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()

Create seperate CV file :

s.no	 Name Age Mark
1	
2	      Ram 20 85
3	      Sam 21 90
4 	    Raj 22 75
5	      John 23 80
6	      Kumar 24 95
