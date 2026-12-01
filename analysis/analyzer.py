import pandas as pd


def analyze_dataset(filepath):
    df = pd.read_csv(filepath)

    column_info = []

    for column in df.columns:
        column_info.append({
            "name": column,
            "type": str(df[column].dtype),
            "missing": int(df[column].isnull().sum()),
            "unique": int(df[column].nunique())
        })

    result = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_info": column_info
    }

    return result