import pandas as pd
import matplotlib.pyplot as plt

#1. read the titanic file
df = pd.read_excel("titanic_passenger_list.xlsx")

#2. handle fictive data(one passenger shows as 705 years old)
plt = df[df["age"] < 120]   #only keeps rows where the age is under 120 years old, filtering any unrealistic outliers

#3. title + axis labels
plt.xlabel("Alder")
plt.ylabel("Antall passasjerer")

#4. groups the ages into bins
plt.hist(plt["age"].dropna(), bins=20)   #takes age-column, drops NaN-values, groups into 20 bins and draws the bars

#5. display result
plt.show()