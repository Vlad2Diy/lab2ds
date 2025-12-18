import pandas as pd

def group_rare_categories(df, column, threshold):
    """
    Group rare categories in a categorical column into a new category 'Other'.
    """
    # Порахувати частоту кожної категорії
    counts = df[column].value_counts()
    # Визначити рідкі категорії
    rare_categories = counts[counts < threshold].index
    # Замінити рідкі категорії на 'Other'
    df[column] = df[column].replace(rare_categories, 'Other')
    return df

def one_hot_encode(df, column):
    """
    Perform one-hot encoding on a categorical column.
    """
    df_encoded = pd.get_dummies(df, columns=[column], prefix=column)
    return df_encoded

# Example data
data = {'color': ['red', 'blue', 'green', 'blue', 'red', 'yellow', 'green']}
df = pd.DataFrame(data)

# Apply the functions to the dataset
df = group_rare_categories(df, 'color', 2)
df_encoded = one_hot_encode(df, 'color')
print(df_encoded)
