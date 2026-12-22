import pandas as pd   #imports pandas and shortens name
import matplotlib.pyplot as plt   #imports matplotlib and shortens name

#BARPLOT OF BRANDVALUES.XLSX
#Display the value ($ billions = milliarder) of each brand

#1. read brandvalues 
df = pd.read_excel("brandvalues.xlsx")   #places the xlsx-file in a table called df (dataframe)

#2. create columns, names along x and values along y
plt.bar(df["Brand"], df["Value ($ billions)"])   #each column is a "brand", the height of each column visualizes the value of each brand

#3. add titles
plt.title("Merkeverdi per selskap")   #title of the barplot
plt.xlabel("Merke")   #name of x-axis
plt.ylabel("Verdi ($ milliarder)")   #name of y-axis

#4. rotate labels for readability
plt.xticks(rotation=45)   #rotates the x-axis label 45 degrees so they are readable

#5. display the bar chart plot
plt.show()