import numpy as np 
from pathlib import Path

def load_dataset(name, data_dir="data"):
    path = Path("data") / f"{name}.npz"

    with np.load(path, allow_pickle=False ) as data:
        return {
            "X_train": data["X_train"].astype(np.float64),
            "y_train": data["y_train"].astype(np.int64),
            "X_val": data["X_val"].astype(np.float64),
            "y_val": data["y_val"].astype(np.int64),
            "X_test": data["X_test"].astype(np.float64),
            "y_test": data["y_test"].astype(np.int64),
        }


class Standardizer:

    def __init__(self):
        self.mean_ = None
        self.std_ = None

    def fit(self, X_train):
        self.mean_ = np.mean(X_train, axis = 0)
        self.std_ = np.std(X_train, axis=0, ddof=0)
        self.std_ = self.std_.copy()

        for j in range(len(self.std_)):
            if self.std_[j] == 0.0:
                self.std_[j] = 1.0

        return self

    def transform(self, X):
        return (X - self.mean_) / self.std_

    def preprocessing(self, X_train):
        return self.fit(X_train).transform(X_train)

    
def map_features_xor(X: np.ndarray):
    """phi_xor(x) = (x1, x2, x1 * x2)^T."""
    x1, x2 = X[:, 0], X[:, 1]
    return np.column_stack([x1, x2, x1 * x2])


def map_features_circles(X: np.ndarray):
    """phi_circles(x) = (x1, x2, x1^2 + x2^2)^T."""
    x1, x2 = X[:, 0], X[:, 1]
    return np.column_stack([x1, x2, x1**2 + x2**2])


def check_dataset_and_preprocessing(name: str, data: dict):
    """
    Controllo 1 della Sezione 4:
    - shape degli split
    - valori finiti in X
    - label strettamente in {0, 1}
    - media ~ 0 e std ~ 1 su X_train dopo la standardizzazione
    """
    expected_sizes = {"train": 6000, "val": 2000, "test": 1000}
    report = {"dataset": name, "splits": {}}

    for split, expected_n in expected_sizes.items():
        X = data[f"X_{split}"]
        y = data[f"y_{split}"]

        assert X.shape == (expected_n, 2), f"{name} X_{split} wrong shape: {X.shape}"
        assert y.shape == (expected_n,), f"{name} y_{split} wrong shape: {y.shape}"
        assert np.all(np.isfinite(X)), f"{name} X_{split} contains NaN or Inf"
        assert set(np.unique(y)).issubset({0, 1}), f"{name} y_{split} label not valid"

        report["splits"][split] = {
            "X_shape": list(X.shape),
            "y_shape": list(y.shape),
            "all_finite": True,
            "unique_labels": [int(v) for v in np.unique(y)],
        }

    scaler = Standardizer()
    X_train_std = scaler.fit_transform(data["X_train"])
    mean_after = np.mean(X_train_std, axis=0)
    std_after = np.std(X_train_std, axis=0, ddof=0)

    assert np.allclose(mean_after, 0.0, atol=1e-12), f"Media non nulla: {mean_after}"
    assert np.allclose(std_after, 1.0, atol=1e-12), f"Std non unitaria: {std_after}"

    report["train_mean_after_std"] = mean_after.tolist()
    report["train_std_after_std"] = std_after.tolist()
    return report
    