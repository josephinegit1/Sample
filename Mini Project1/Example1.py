import pandas as pd

data ={"Name":["Alice","Bob","CHarlie"],
       "Age":[25,30,35],
       "Salary":[50000,60000,70000]}
df = pd.DataFrame(data)
print(df)

df= pd.read_csv(r'C:\Users\Admin\Desktop\Python Projects\Mini Project1\Book-2.csv')
print(df.head())