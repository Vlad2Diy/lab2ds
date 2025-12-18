import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler


def apply_min_max_scaling(df, columns):
    scaler = MinMaxScaler()
    df_scaled = df.copy()
    df_scaled[columns] = scaler.fit_transform(df_scaled[columns])
    return df_scaled


def apply_standard_scaling(df, columns):
    scaler = StandardScaler()
    df_scaled = df.copy()
    df_scaled[columns] = scaler.fit_transform(df_scaled[columns])
    return df_scaled


def apply_robust_scaling(df, columns):
    scaler = RobustScaler()
    df_scaled = df.copy()
    df_scaled[columns] = scaler.fit_transform(df_scaled[columns])
    return df_scaled


# Example data
data = {
    'feature1': [1, 2, 3, 4, 5],
    'feature2': [10, 20, 30, 40, 50],
    'feature3': [100, 200, 300, 400, 500]
}
df = pd.DataFrame(data)

# Apply scaling
df_min_max_scaled = apply_min_max_scaling(df, ['feature1', 'feature2', 'feature3'])
df_standard_scaled = apply_standard_scaling(df, ['feature1', 'feature2', 'feature3'])
df_robust_scaled = apply_robust_scaling(df, ['feature1', 'feature2', 'feature3'])

print("Min-Max Scaled Data:")
print(df_min_max_scaled)
print("\nStandard Scaled Data:")
print(df_standard_scaled)
print("\nRobust Scaled Data:")
print(df_robust_scaled)
