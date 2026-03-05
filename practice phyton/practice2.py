import pandas as pd

s = pd.Series([100,200,300,400,500], index=['a','b','c','d', 'e'])

data = {"name": ["Alice", "Bob"], "age": [25, 39]}

df = pd.DataFrame(data)
#print(df)
#print(s.dtype)
#print(s['a'])
#print()
dfl = pd.read_csv("data.csv")

#print(dfl.shape)
#print(dfl.columns)
#print(dfl.dtypes)
#print(dfl.info)
print(dfl.describe())
#print(f"total {dfl.isnull().sum()}")

# Use str.isnumeric() to check
df_clean = dfl[dfl['salary'].astype(str).str.isnumeric()]

# Convert to integer
df_clean['salary'] = df_clean['salary'].astype(int)

# Filter salary less than 5000
df_fsalary = df_clean[(df_clean['salary'] > 5000) & (df_clean['salary'] < 8000)]

# Filter region in the North
df_fregion = dfl[dfl['region'] == "North"]

#Filter name starting with A
#df_fname = dfl[dfl["name"].str.get(0) == 'A']
df_fname = dfl[dfl['name'].str.startswith('A')]

print ("\tOriginal Data\n")
print(df_clean )
print("\nsalary between 5000 and 8000\n")
print(df_fsalary)

print("\n\tRegion in the North\n")
print(df_fregion)

print("\n\tName the start with A\n")
print(df_fname)
print()

df_clean["bonus"] = df_clean["salary"] * 0.10

df_clean.info
#print( df_clean)

df_clean["category"] = df_clean["salary"].apply(lambda x: "High" if x > 6000 else "low")

print( df_clean)

df_clean =df_clean.sort_values("salary", ascending=False)
print("\nsort")
print(df_clean)

df_clean["tax"] = df_clean["salary"].apply(lambda x: x * .15)

df_clean["net"] = df_clean["salary"] +  df_clean["bonus"]

df_clean["flag"] = df_clean["net"].apply(lambda x: "High" if x > 9000 else 'Medium' if x > 6000 else "low")

print("\nTax cut")
print(df_clean)

df_clean["salary"].sum()
df_clean["salary"].mean()
df_clean["salary"].std()
df_clean["age"].sum()
df_clean["age"].mean()
df_clean["age"].std()

aggr =df_clean.agg({
    "salary": ["sum", "mean"],
    "age": ["min", "max"]
})
print("Agg")
print(aggr)

df_clean["salary"].mean()
df_clean["employee_id"].count()

aggr2 =df_clean.agg({
    "salary": ["average"],
    "employee_id": ["count"]
})

print("Agg no 2")
print(aggr2)

group = df_clean.groupby("region").agg({
    "bonus": ["sum", "mean"],
    "age" : "max"
})

print("Agg no 2")
print(df_clean)
result = df_clean.groupby("region")["bonus"].sum().reset_index()

print("reset")
print(result)

sdf = pd.read_csv("sales_data.csv")

sdf_clean = sdf[sdf['sales_amount'].astype(str).str.isnumeric()]
# Convert to integer
sdf_clean['sales_amount'] = sdf_clean['sales_amount'].astype(int)

print(sdf_clean)

#Total sales per region.
result1 = sdf_clean.groupby("region")["sales_amount"].sum().reset_index(name="total")
print(f"\n{result1}\n")

#Total sales per region and product.
result2 = sdf_clean.groupby(["region", "product"])["sales_amount"].sum().reset_index(name="total")
print(f"\n{result2}\n")

#Top region by revenue.
result3 = sdf_clean.groupby("region")["sales_amount"].sum().sort_values(ascending=False).head(1).reset_index(name="total")
print(f"\n{result3}\n")
