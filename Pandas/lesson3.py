import pandas as pd
# Reading external datasets 
df = pd.read_csv("datasets/students.csv")

print(df)

df = pd.read_csv("datasets/students.csv",
                 usecols=["Name","Marks"]
                 )
print(df)

df = pd.read_csv("datasets/students.csv",nrows =3)
print(df)
