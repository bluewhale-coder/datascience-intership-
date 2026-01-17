import pandas as pd
import random

data=[]
for i in range(1000):
    data.append([
        f"C{random.randint(1,200)}",
        pd.to_datetime("2024-01-01")+
        pd.to_timedelta(random.randint(0,90),unit='D'),
        random.randint(100,5000)
    ])
    df=pd.DataFrame(data,columns=["customer_id","purcchase_data","amount"])
    df.to_csv("customer_purchases.csv",index=False)
    print("1000 records created successfully")