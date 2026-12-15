import pandas as pd
df=pd.DataFrame({
    "rollno":[101,102,103,104,105],
    "name":["a","b","c","d","e"],
    "dept":["IT","CSE","AIML","AIML","IT"],
    "mark":[60,35,43,56,78],
    "DOB":pd.to_datetime(
        ["2002-12-06","2001-08-25","2005-12-06","2002-07-25","2003-07-23"])
})
print(df)

#for print sample 5 records
print (df.head(3))
#for print sample 5 records at bottom
print(df.tail(3))
print("\n")
print(df['rollno'])
print("\n")
print(df[["rollno","name","dept"]])
print("\n")
df["status"]=["Pass","Fail","Pass","Fail","Pass"]
print(df)
print("\n")
df["birthyear"]=df["DOB"].dt.year
print(df)
df["birthmonth"]=df["DOB"].dt.month
print(df)
df["birthdate"]=df["DOB"].dt.day
print(df)
#filter by row based on condition
f1=df[df["dept"]=="AIML"]
print(f1)
#exercise: filter the records based on marks>=45
f2=df[df["mark"]>=45]
print(f2)
print("\n")
f3=df[(df["dept"]=="AIML") & (df["mark"]>=45)]
print(f3)
print("\n")

