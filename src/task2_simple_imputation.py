import pandas as pd

def impute_missing_values(df):
    """
    Impute missing values in the dataset:
    - column 'A' -> mean
    - column 'B' -> median
    - other numeric columns -> median
    - categorical columns -> mode
    """
    df_imputed = df.copy()

    for col in df_imputed.columns:
        if col == 'A':  # явно для A -> mean
            mean_val = df_imputed[col].mean()
            df_imputed[col].fillna(mean_val, inplace=True)
        elif col == 'B':  # явно для B -> median
            median_val = df_imputed[col].median()
            df_imputed[col].fillna(median_val, inplace=True)
        elif pd.api.types.is_numeric_dtype(df_imputed[col]):
            median_val = df_imputed[col].median()
            df_imputed[col].fillna(median_val, inplace=True)
        else:
            mode_val = df_imputed[col].mode()[0]
            df_imputed[col].fillna(mode_val, inplace=True)

    return df_imputed
