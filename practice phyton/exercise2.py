import pandas as pd
import numpy as np

#Input: sales_data.csv
#Steps:
#1. Load data.
sdf = pd.read_csv("sales_data.csv")
edf = pd.read_csv("employee_data.csv") #employee data
tdf = pd.read_csv("transactions_data.csv") #transaction data

#2. Validate schema.

print(f"\nEmployee Data:\n{edf.dtypes}\n\n{edf}")
print(f"\nTransaction Data:\n{tdf.dtypes}\n\n{tdf}")
print(f"\nSales Data:\n{sdf.dtypes}\n\n{sdf}")

#3. Clean missing values.
#4. Remove invalid records.
edf = edf[edf["employee_id"].astype(str).str.strip() != ""]
edf = edf[edf["name"].astype(str).str.strip() != ""]
edf = edf[edf["age"].astype(str).str.strip() != ""]
edf = edf[edf["department"].astype(str).str.strip() != ""]
edf = edf[edf["region"].astype(str).str.strip() != ""]
edf = edf[edf["salary"].astype(str).str.strip() != ""] 
edf = edf[edf["joining_date"].astype(str).str.strip() != ""] 


edf["salary"] = pd.to_numeric(edf["salary"], errors="coerce") 
edf["age"] = pd.to_numeric(edf["age"], errors="coerce")
edf["joining_date"] = pd.to_datetime(edf["joining_date"], errors="coerce")

edf = edf.dropna(subset=["salary", "age", "joining_date"])

edf["age"] = edf["age"].astype(int)

print(f"\nEmployee Data(after cleaning):\n{edf}\n")

tdf = tdf[tdf["transaction_id"].astype(str).str.strip() != ""]
tdf = tdf[tdf["customer_id"].astype(str).str.strip() != ""]
tdf = tdf[tdf["region"].astype(str).str.strip() != ""]
tdf = tdf[tdf["amount"].astype(str).str.strip() != ""]
tdf = tdf[tdf["status"].astype(str).str.strip() != ""]

tdf["transaction_id"] = pd.to_numeric(tdf["transaction_id"], errors="coerce").astype(int)
tdf["amount"] = pd.to_numeric(tdf["amount"], errors="coerce")

tdf = tdf.dropna(subset=["transaction_id", "amount"])

tdf["amount"] = tdf["amount"].astype(int)
print(f"\nTransaction Data(after cleaning):\n{tdf}\n")

#required_fields = [ "order_id", "customer", "region", "product", "category", "sales_amount", "order_date" ] 

#for field in required_fields: 
#    sdf = sdf[sdf[field].astype(str).str.strip() != ""]  

sdf = sdf[sdf["order_id"].astype(str).str.strip() != ""]
sdf = sdf[sdf["customer"].astype(str).str.strip() != ""]
sdf = sdf[sdf["region"].astype(str).str.strip() != ""]
sdf = sdf[sdf["product"].astype(str).str.strip() != ""]
sdf = sdf[sdf["category"].astype(str).str.strip() != ""]
sdf = sdf[sdf["sales_amount"].astype(str).str.strip() != ""] 
sdf = sdf[sdf["order_date"].astype(str).str.strip() != ""] 


sdf["order_id"] = pd.to_numeric(sdf["order_id"], errors="coerce") 
sdf["sales_amount"] = pd.to_numeric(sdf["sales_amount"], errors="coerce")
sdf["order_date"] = pd.to_datetime(sdf["order_date"], errors="coerce")

clean_sdf = sdf.dropna(subset=["order_id", "sales_amount", "order_date"])
print(f"\nSales Data(after cleaning):\n{clean_sdf}\n")

# Calculate the mean of valid numeric values
mean_value = sdf['sales_amount'].mean()
sdf = sdf.dropna(subset=["order_id", "order_date"])

sdf["sales_amount"] = sdf["sales_amount"].fillna(mean_value).astype('int64')

print(f"\nSales Data(after filling):\n{sdf}\n")

#5. Add computed columns.
today = pd.Timestamp.today()

edf["tenure_years"] = (today - edf["joining_date"]).dt.days / 365

#6. Aggregate by region.


#7. Export clean data.

#Export summary.
#employee_data.csv Exercises:

#Filter salary > 6000
fsalary = edf[edf["salary"] > 6000]

print(f"\nSalary > 6000:\n{fsalary}")

#Replace missing salary


#Handle invalid salary ("abc")

#Parse joining_date
print("\nAggregate by region:")

#Group by department
employee_group = edf.groupby("department")["salary"].sum().reset_index(name="total")
print(f"\nGroup by department:\n{employee_group}\n")

#Calculate total payroll
total_pay = edf["salary"].sum()

#Add tax column
edf["tax"] = edf["salary"] * .15
print(f"\nTax column, Tenure and High earners:")

#Identify high earners
#Other ways
#edf["flag"] = edf["salary"].apply(lambda x: "High" if x > 7500 else 'Medium' if x > 6000 else "low")
#edf["flag"] = np.select( [ edf["salary"] > 7500, edf["salary"] > 6000 ], [ "High", "Medium" ], default="low" )

edf["flag"] = pd.cut( 
    edf["salary"], 
    bins=[-np.inf, 6000, 7500, np.inf], 
    labels=["low", "Medium", "High"]
    )

print(edf)


#sales_data.csv Exercises:

#Convert sales_amount to numeric

#Remove invalid rows

#Fill missing values

#Group by region

#Group by product
print(f"\nGroup by Product:")
per_product = sdf.groupby("product")["sales_amount"].sum().reset_index(name="total_sales")
print(per_product)

#Group by category
print(f"\nGroup by Category:")
per_category = sdf.groupby("category")["sales_amount"].sum().reset_index(name="total_sales")
print(per_category)

#Calculate revenue per region
revenue = sdf.groupby(["region"])["sales_amount"].sum().reset_index(name="total_sales")
print(f"\nRevenue per region(sales):")
print(revenue)

region_summary = edf.groupby("region").agg( 
    employee_count=("employee_id", "count"), 
    avg_salary=("salary", "mean"), 
     avg_age=("age", "mean"), 
    avg_tenure=("tenure_years", "mean") 
    ).reset_index() 

print("\nRegion Summary:\n", region_summary)
#Multi-level groupby (region + category)
#df = sdf.set_index(["region", "category"])["sales_amount"].sum(level=[0,1])

print("\nMulti-level groupby (region + category):")
#print(df)
group_reg_prod_cat = sdf.groupby(["region", "category", "product"], as_index=True)["sales_amount"].sum()

result_aggr = ( sdf.groupby(["region", "category", "product"], as_index=True) 
               .agg(total_sales=("sales_amount", "sum")) )

print(f"\nGroup by, region, product and category(Aggr):") 
print(result_aggr)
print(f"\nGroup by, region, product and category:")
print(group_reg_prod_cat)

#Stransactions_data.csv Exercises:

#Remove duplicate transactions
tdf.drop_duplicates(inplace = True)
print("\nRemove duplicate transactions:")
print(tdf)
#Handle invalid amount

#Filter only Completed transactions
complete_transaction = tdf[tdf["status"] == "Completed"]
print("\nCompleted transactions:")
print(complete_transaction)

#Total revenue by region
total_revenue = tdf.groupby("region")["amount"].sum().reset_index(name="total_revenue")
print("\nTotal revenue by region(transactions):")
print(total_revenue)

#Identify top customer
top_customer = sdf.groupby("customer")["sales_amount"].sum().sort_values(ascending=False).head(1).reset_index(name="amount spent")
print("\nTop customer:")
print(top_customer)

#Count failed transactions
failed_transaction = tdf[tdf["status"] == "Failed"].count()
print("\nNumber of Failed transactions:")
print(failed_transaction)