import pandas as pd
# SERIES
marks = pd.Series([70,80,90,100])
print(marks)

series1 = pd.Series(
    [10,20,30],
    index = ["A","B","C"]
                    )

print(series1)

print(series1["B"])

print(series1.iloc[2])

print("maximum",marks.max())
print("Minimum",marks.min())
print("Average",marks.mean())
