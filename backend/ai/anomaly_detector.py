from sklearn.ensemble import IsolationForest

model = IsolationForest(
    contamination=0.10,
    random_state=42
)

sample_data = [
    [40],
    [45],
    [50],
    [55],
    [60],
    [65],
    [70]
]

model.fit(sample_data)


def detect_anomaly(value):

    result = model.predict([[value]])

    return result[0] == -1