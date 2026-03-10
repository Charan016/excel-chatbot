import pandas as pd 
import matplotlib.pyplot as plt


df = pd.read_excel("Sales_Data2.xlsx")

# print(df.columns)
df["date"] = pd.to_datetime(df["Year"].astype(str) + "-01-01")
filterd_df = df[df["Year"] == 2024]
state_gallons = filterd_df.groupby("State/Province")["Trade Sales Gallons"].sum().reset_index()
plt.bar(state_gallons["State/Province"], state_gallons["Trade Sales Gallons"])
plt.xlabel("State")
plt.ylabel("Total Gallons")
plt.title("Total Gallons by State")
plt.xticks(rotation=45)
plt.show()
# df[""]
# top_rows = df.head(5)
# print(top_rows)
