import pandas as pd

def target_encode_smoothing(df, column, target, k):
    # Загальне середнє таргету
    global_mean = df[target].mean()
    
    # Середнє таргету по категоріях
    category_stats = df.groupby(column)[target].agg(['mean', 'count'])
    
    # Застосовуємо smoothing
    category_stats['encoded'] = (category_stats['mean'] * category_stats['count'] + global_mean * k) / (category_stats['count'] + k)
    
    # Створюємо мапінг категорія -> закодоване значення
    mapping = category_stats['encoded'].to_dict()
    
    # Додаємо нову колонку в датафрейм
    df[column + '_encoded'] = df[column].map(mapping)
    
    return df

# Example data
data = {
    'color': ['red', 'blue', 'green', 'red', 'blue', 'green'],
    'target': [1, 0, 0, 1, 1, 0]
}
df = pd.DataFrame(data)

# Apply the function
df_encoded = target_encode_smoothing(df, 'color', 'target', k=2)
print(df_encoded)
