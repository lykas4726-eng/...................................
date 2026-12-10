import pandas as pd


def pandas_summary(data):
    df = pd.DataFrame(data)
    return df.groupby("city")["sales"].sum().sort_values(ascending=False)
