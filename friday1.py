import pandas as pd 

df = pd.read_csv("employees.csv")
print("Original Dataset:")
print(df)

print("\nDataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print(df.duplicated().sum(),"duplicate records found")
df = df.drop_duplicates()
print("after removing duplicates, Dataset Shape:", df.shape)

#Convert Salary to numeric
df["Salary"] = pd.to_numeric(df["Salary"],errors="coerce")
print(df)

#Replace missing salary values with average salary
average_salary = df["Salary"].mean()
df["Salary"] = df["Salary"].fillna(average_salary)
print(df)

#Convert joiing date into datetime
df["Joining_Date"] = df["Joining_Date"].fillna("2019-06-25")
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"],errors="coerce"
)
df = df[df["Emp_ID"]>0]
print(df)

df = df.dropna(subset=["Emp_ID","Joining_Date"])

print(df)

df["Emp_ID"] = df["Emp_ID"].astype(int)
print(df)

reference_date = pd.Timestamp("2026-01-01")

df["Experience_Years"] = {
    (reference_date = )
}