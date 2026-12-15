import pandas as pd
df=pd.read_csv("mydata.csv")
print(df)
print(df.columns)
#to print shape of the dataset
print(df.shape)
#to display datatype of each column
print(df.dtypes)
f1=df[df["dept"]=="AIML"]
print(f1)
f1.to_csv("AIML_dept.csv",index=False)
print(f1)