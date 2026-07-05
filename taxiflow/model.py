from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

from .config import RANDOM_STATE


def build_model(name):
    builders = {
        "rf": lambda: RandomForestClassifier(
            n_estimators=100, random_state=RANDOM_STATE
        ),
        "logreg": lambda: LogisticRegression(),
        "tree": lambda: DecisionTreeClassifier(random_state=RANDOM_STATE),
    }
    if name not in builders:
        raise ValueError(f"unknown model: {name}")
    return builders[name]()
