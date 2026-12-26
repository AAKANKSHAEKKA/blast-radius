import joblib

model = joblib.load("detector/model.joblib")


def detect(traffic):
    """Return the set of source devices sending attack traffic."""
    predictions = model.predict(traffic[list(model.feature_names_in_)])
    return set(traffic.source[predictions == 1])