import pandas as pd

from .config import NIGHT_START_HOUR, NIGHT_END_HOUR, AIRPORT_LOCATION_IDS


def add_features(df):
    df = df.copy()
    pickup = pd.to_datetime(df["pickup_datetime"])
    dropoff = pd.to_datetime(df["dropoff_datetime"])

    df["hour"] = pickup.dt.hour
    df["is_night"] = (
        (df["hour"] >= NIGHT_START_HOUR) | (df["hour"] <= NIGHT_END_HOUR)
    ).astype(int)

    minutes = (dropoff - pickup).dt.total_seconds() / 60.0
    minutes = minutes.replace(0, 1)
    df["speed"] = df["trip_distance"] / (minutes / 60.0)

    df["is_airport"] = df["pickup_location_id"].isin(AIRPORT_LOCATION_IDS).astype(int)
    return df


def add_target(df, tip_threshold):
    df = df.copy()
    tip_fraction = df["tip_amount"] / df["fare_amount"]
    df["target"] = (tip_fraction >= tip_threshold).astype(int)
    return df
