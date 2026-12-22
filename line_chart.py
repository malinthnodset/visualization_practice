import pandas as pd
import matplotlib.pyplot as plt

#LINECHART OF MARATHONRECORDS.XLSX
#Display the mens and womens records over age

#1. read marathonrecords 
df = pd.read_excel("marathonrecords.xlsx")

#2. gather mens results, adds label
plt.plot(df["Age (years)"], df ["Male Record (minutes)"], label="Menn")

#3. gather womens results, adds label
plt.plot(df["Age (years)"], df["Female Record (minutes)"], label="Kvinne")

#4. add title and axis names
plt.title("Marathon tider i forskjellige aldre")
plt.xlabel("Alder (år)")
plt.ylabel("Rekordtid (minutter)")

#5. add legend to seperate the lines
plt.legend()   #gives a legend which tells the reader which line is connected to which label

#6. display linechart
plt.show()