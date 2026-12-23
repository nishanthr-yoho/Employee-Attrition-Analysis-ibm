# %%
import os

print(os.getcwd())


# %%
ls .\data


# %%
import pandas as pd
import numpy as np

df = pd.read_csv(
    r"C:\Users\hp\Desktop\Employee-Attrition-Analysis\data\employee_attrition.csv"
)

df.head()


# %%
df.shape


# %%
df.info()

# %%
df.describe()


# %%
df.isna().sum()


# %%
# Business Questions

1. Which department has the highest employee attrition?

2. Does employee age influence employee attrition?

3. Does monthly income affect employee attrition?

4. Which job roles have the highest attrition rate?

5. Does years of experience at the company influence employee retention?

# %% [markdown]
# 


