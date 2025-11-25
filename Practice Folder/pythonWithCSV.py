import pandas as pd
import csv 

# #Access CSV through CSV file
# df = pd.read_csv("example.csv")


# #Access Through list/dict of values
# data = {
#     "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan"],
#     "Age": [25, 30, 28, 35, 40],
#     "Department": ["HR", "IT", "Finance", "IT", "HR"],
#     "Salary": [50000, 60000, 55000, 65000, 70000]
# }

# df = pd.DataFrame(data)
# df.to_csv("example_toCSV.csv", index=False)


#Access using the CSV library

# with open("example.csv", newline="") as csvfile:
#     reader = csv.reader(csvfile)
#     for row in reader:
#         print(row)


# #Creating a new Row with Pandas

# new_row = {"Name": "Fiona", "Age": 29, "Department": "Finance", "Salary": 58000}

# df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=False)

# print(df.head(6))


# #Creating a CSV from a text file
# df = pd.read_csv("employees.txt")

# df.to_csv("employees-from-txt.csv", index=False)

# #text to csv, but with specific delimiters

# df = pd.read_csv("employees-from-txt.csv", delimiter="\t")
# df = pd.read_csv("employees-from-txt.csv", delimiter="|")

# #text to csv, but with engine for multi-character

# df = pd.read_csv("employees-from-txt.csv", delimiter = " - ", engine = "python")

#text file cleanup in case we used commas for exactly one column

with open("employees.txt", "r") as file:
    lines = file.readlines()

cleaned_names = [line.strip().strip(",") for line in lines if line.strip()]

df = pd.DataFrame(cleaned_names, columns=["Name"])

df["URL_Canada"] = ""
df["URL_US"] = ""
df["URL_Broad"] = ""
df["URL_CAN_TO_US"] = ""
df["URL_US_TO_CAN"] = ""

df.to_csv("output.csv", index=False, columns=["Name", "URL_Canada", "URL_US", "URL_Broad", "URL_CAN_TO_US", "URL_US_TO_CAN"])


# print(df.head(-2))