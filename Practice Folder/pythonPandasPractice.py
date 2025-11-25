import pandas as pd
import csv 

#Access CSV through CSV file
df = pd.read_csv("example.csv")


#Access Through list/dict of values
data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Jacob"],
    "Age": [25, 30, 28, 35, 40, 32],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "IT"],
    "Salary": [65000, 60000, 55000, 65000, 70000, None]
}


df = pd.DataFrame(data)

# Prints Last 5 rows or N Rows
# print(df.tail())

# Prints Count of X Rows, X Columns
# print (df.shape)


#Prints Column Names
# print(df.columns)

#Prints Summary of data types, and also null/non-null values
# print(df.info())


#Selecting a Column, and Multiple Columns
# print(df[["Name"]])
# print(df[["Name", "Age"]])


#Filtering Rows
# print(df[df["Age"] > 30])
# print(df[(df["Department"] == "IT") & (df["Salary"] > 60000)])


#Sorting Data
# print(df.sort_values("Age"))
# print(df.sort_values(by=["Age", "Salary"]))
# print(df.sort_values("Salary", ascending=False))

#Adding Columns
# df["Bonus"] = df["Salary"] * .10
# print(df)

#Summarizing Data
# print(df["Salary"].mean())
# print(df["Salary"].max())
# print(df["Salary"].min())
# print(df.describe())

#Grouping and Aggregation

# print(df.groupby("Department")["Salary"].mean())
# print(df.groupby("Department")["Name"].count())

#Handling Missing Data

# print(df["Salary"].mean())

# df["Salary"].fillna(df["Salary"].mean())
# df.dropna()

#Alternative Way to Handle Missing Data
print(f"before changes\n {df}")
df.loc[:, "Salary"] = df["Salary"].fillna(52000)
print(f"After Changes\n {df}")
# print(df)

# print(df.iloc[0:2, 0:2])


#Exporting your Data (to csv)
df.to_csv("employees_updated.csv", index=False)

#Exporting your Data (to txt)
df.to_csv("employees_updated.txt", sep="\t", index=False)

with open("iterate_employees.txt", "w") as f:
    for index, row in df.iterrows():
        f.write(f"{row['Name']} - {row['Age']} - {row['Salary']}\n")

# print(df.head(-2))