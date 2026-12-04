import pandas as pd

data = {
    'Hours Studied': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'Attendance': [60, 55, 60, 52, 65, 70, 66, 22, 77, 86],
    'Marks': [45, 50, 55, 60, 65, 70, 75, 80, 88, 92]
}

df = pd.DataFrame(data)

print(df)

correlation = df['Hours Studied'].corr(df['Marks'])

print("Correlation between Hours studied and marks:", correlation)