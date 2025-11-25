import csv
import pandas as pd



data = {
    "Name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Jacob"],
    "Age": [25, 30, 28, 35, 40, 32],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "IT"],
    "Salary": [65000, 60000, 55000, 65000, 70000, None]
}

df = pd.DataFrame(data)

#basic export Excel
df.to_excel("output.xlsx", index=False)

#exporting to multiple sheets

with pd.ExcelWriter("output_multi.xlsx") as writer:
    df.to_excel(writer, sheet_name="Sheet1", index=False)
    df.to_excel(writer, sheet_name="Sheet2", index=False)


#exporting with basic formatting

df.to_excel(
    
    "output_formated.xlsx",
    index=False,
    columns=["Name", "Salary"],
    startrow = 1,
    sheet_name= "Employees"

)