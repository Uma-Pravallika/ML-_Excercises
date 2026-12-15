#exercise: create dataframe for employees with following fields empno empname gender dept salary dataof joining
#empno   empname   gender  dept  salary     doj
#101      a        Female   IT      25000   2000-12-08
#1.filter employees of IT and female emp and salary >= 20000
#2.filter the employees joining year is 2000
#3. with emp salary add +5000 for each emp and create new column as tot_sal
import pandas as pd
df = pd.DataFrame({
    "empno":[101,102,103,104,105],
    "empname":["a","b","c","d","e"],
    "gender":["F","M","F","M","F"],
    "dept":["IT","AIML","CSE","CSE","IT"],
    "salary":[24000,19000,36000,45000,30000],
    "doj":pd.to_datetime(["2000-10-07","2012-08-06","1987-09-05","2003-07-12","2014-05-04"])
})
print(df)
#1
f1 = df[(df["dept"]=="IT") & (df["gender"]=="F") & (df["salary"]>=20000)]
print(f1)
df["joining_year"]=df["doj"].dt.year
f2 = df[df["joining_year"]==2000]
print(f2)
df["total_sal"]=df["salary"]+5000
print(df)