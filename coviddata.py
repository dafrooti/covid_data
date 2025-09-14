import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("covid_data.csv")

df = df.drop(columns = ["Unnamed", "OBJECTID", "Last_Update", "Lat", "Long_", "Admin2", "FIPS", "Combined_Key"])

df["Province_State"].fillna(value = "", inplace = True)


# top 10 confirmed countries
confirmed10 = pd.DataFrame(df.groupby("Country_Region")["Confirmed"].sum().nlargest(10).sort_values(ascending = True))

# print(confirmed10.shape)
# print(confirmed10.info())

# confirmed10 = confirmed10.reset_index()
# print(confirmed10.head(10))

# plt.barh(confirmed10.index, confirmed10["Confirmed"], color = 'red', height = 0.5)
# plt.title("Top 10 Confirmed Cases")
# plt.show()


# top 10 deaths countries
deaths10 = pd.DataFrame(df.groupby("Country_Region")["Deaths"].sum().nlargest(10).sort_values(ascending = True))

# print(confirmed10.shape)
# print(confirmed10.info())

# confirmed10 = confirmed10.reset_index()
# print(confirmed10.head(10))

# plt.barh(deaths10.index, deaths10["Deaths"], color = 'red', height = 0.5)
# plt.title("Top 10 Deaths Cases")
# plt.show()

# top 10 recoveries countries
recover10 = pd.DataFrame(df.groupby("Country_Region")["Recovered"].sum().nlargest(10).sort_values(ascending = True))

# print(confirmed10.shape)
# print(confirmed10.info())

# confirmed10 = confirmed10.reset_index()
# print(confirmed10.head(10))

plt.barh(recover10.index, recover10["Recovered"], color = 'red', height = 0.5)
plt.title("Top 10 Recovery Cases")
plt.show()