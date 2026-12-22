
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Create a dataset
data = {
    'Age': [20, 25, 30, 35, 40],
    'Salary': [20000, 30000, 40000, 50000, 60000]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Min-Max Scaling
min_max = MinMaxScaler()
minmax_data = min_max.fit_transform(df)

print("\nMin-Max Scaled Data:")
print(pd.DataFrame(minmax_data, columns=df.columns))

# Standardization
standard = StandardScaler()
standard_data = standard.fit_transform(df)

print("\nStandardized Data:")
print(pd.DataFrame(standard_data, columns=df.columns))
