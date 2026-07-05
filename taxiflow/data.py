import pandas as pd

from .config import MAX_TRIP_DISTANCE, MAX_FARE_AMOUNT


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):
    df = df.dropna()
    df = df[df["fare_amount"] > 0]
    df = df[df["trip_distance"] < MAX_TRIP_DISTANCE]
    df = df[df["trip_distance"] > 0]
    df = df[df["passenger_count"] > 0]
    df = df[df["fare_amount"] < MAX_FARE_AMOUNT]
    return df.copy()
