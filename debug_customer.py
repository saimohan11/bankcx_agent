# debug_customer.py

import pandas as pd
from config.settings import CUSTOMERS_CSV

df = pd.read_csv(CUSTOMERS_CSV)

print("CSV PATH:")
print(CUSTOMERS_CSV)

print("\nHEAD:")
print(df.head())

print("\nDTYPES:")
print(df.dtypes)

print("\nCUSTOMER IDS:")
print(df["customer_id"].head(20).tolist())