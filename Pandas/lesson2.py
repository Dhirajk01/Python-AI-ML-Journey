import pandas as pd
#DATAFRAMES
data ={
    "name" : ["rahul","aman","priya","ravi","neha"],
    "age" : [21,22,20,23,21],
    "marks" : [85,90,95,78,88]
}

df = pd.DataFrame(data)
print(df)

print(df.shape)
print(df.size)

print(df["name"])

print(df[["name","marks"]])

print(df.head(3))
print(df.tail(2))

print(df["marks"].mean())

print(df["marks"].max())