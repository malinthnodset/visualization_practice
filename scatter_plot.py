import pandas as pd
import matplotlib.pyplot as plt

#SCATTERPLOT OF MARATHONRECORDS.XLSX
#Display the average low tempratures with the average snowfall

#1. read the csv-file
df = pd.read_excel("snow.xlsx")   #reads the snow.csv-file and saves it as df(dataframe)

#2. create columns, names along x and values along y
plt.scatter(df["Average Low Temperature"], df["Average Snowfall"])

#3. add titles
plt.title("Average low temperature and snowfall")
plt.xlabel("Average Low Temperature")
plt.ylabel("Snowfall (in centimetre)")

#4. display the bar chart plot
plt.show()