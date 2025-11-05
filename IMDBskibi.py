import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("IMDB Dataset.csv")
print(df.head(10))
print(df.info())

print(df.isnull().sum())

plt.hist(df["Runtime"])
plt.ylabel("Count of movies")
plt.xlabel("Runtime")
plt.show()


plt.hist(df["IMDB_Rating"])
plt.ylabel("Count of movies")
plt.xlabel("IMDB rating")
plt.show()


df["Runtime"].unique()

bins_time = np.arange(80,230,10)
plt.hist(df["Runtime"], edgecolor ="black", bins=bins_time, color="g")
plt.ylabel("Count of movies")
plt.xlabel("Runtime")
plt.show()

bins_rating= np.arange(10,1,5)
plt.hist(df["IMDB_Rating"], edgecolor ="black", bins= bins_rating, color="g")
plt.ylabel("Count of movies")
plt.xlabel("IMDB Rating")

plt.show()