from dataclasses import dataclass

NIGHT_START_HOUR = 22
NIGHT_END_HOUR = 5
AIRPORT_LOCATION_IDS = (132, 138)
MAX_TRIP_DISTANCE = 100
MAX_FARE_AMOUNT = 500
DRIFT_ALERT = 5
GOOD_ACCURACY = 0.73
RANDOM_STATE = 0
FEATURE_COLUMNS = [
    "passenger_count",
    "trip_distance",
    "hour",
    "is_night",
    "speed",
    "is_airport",
    "payment_type",
]


@dataclass
class Config:
    data_path: str = "data.csv"
    model: str = "rf"
    tip_threshold: float = 0.18
    train_fraction: float = 0.8
    output_dir: str = "output"


def load_config(path="config.txt"):
    values = {}
    with open(path) as config_file:
        for line in config_file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return Config(
        data_path=values.get("data_path", "data.csv"),
        model=values.get("model", "rf"),
        tip_threshold=float(values.get("threshold", 0.18)),
        train_fraction=float(values.get("split", 0.8)),
    )
