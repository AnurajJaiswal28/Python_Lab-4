import pandas as pd

n = int(input())

data = []

for i in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if eligible.empty:
    print("No Eligible Students")
else:
    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(f"{row['Name']} {row['Marks']} {row['Attendance']}")

print("Total Eligible:", len(eligible))
