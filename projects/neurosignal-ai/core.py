"""Synthetic rhythm classification. No clinical or mental-state inference."""
import numpy as np
from scipy.signal import welch
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score

BANDS = {"Delta": (1, 4), "Theta": (4, 8), "Alpha": (8, 13), "Beta": (13, 30)}
LABELS = list(BANDS)
FS = 128


def simulate(label, seed=42, noise=0.6, seconds=8, fs=FS):
    """Independent sinusoid mixtures, arbitrary amplitude units, not real EEG."""
    if label not in BANDS:
        raise ValueError("Unknown rhythm")
    if not 0 <= noise <= 4 or not 4 <= seconds <= 60 or fs != FS:
        raise ValueError("Use noise 0–4, duration 4–60 s, sample rate 128 Hz")
    rng = np.random.default_rng(seed)
    t = np.arange(int(seconds * fs)) / fs
    x = np.zeros_like(t)
    for name, (lo, hi) in BANDS.items():
        amplitude = rng.uniform(1.2, 2.0) if name == label else rng.uniform(0.1, 0.55)
        frequency = rng.uniform(lo + 0.4, hi - 0.4)
        x += amplitude * np.sin(2 * np.pi * frequency * t + rng.uniform(0, 2*np.pi))
    colored = np.cumsum(rng.normal(size=len(t)))
    colored = (colored - colored.mean()) / max(colored.std(), 1e-12)
    x += noise * (rng.normal(size=len(t)) + 0.25 * colored)
    return t, x


def spectrum(x, fs=FS):
    x = np.asarray(x, dtype=float)
    if fs != FS:
        raise ValueError("This model supports 128 Hz only")
    if x.ndim != 1 or not 4*fs <= len(x) <= 60*fs:
        raise ValueError("Provide one channel with 4–60 seconds of samples")
    if not np.isfinite(x).all() or np.std(x) < 1e-10:
        raise ValueError("Signal must be finite and nonconstant")
    return welch(x - x.mean(), fs=fs, nperseg=2*fs, noverlap=fs)


def features(x):
    f, p = spectrum(x)
    # Equal-width frequency bins: sum PSD * df. Bands are disjoint [lo, hi).
    energy = np.array([p[(f >= lo) & (f < hi)].sum() for lo, hi in BANDS.values()])
    total = energy.sum()
    if total <= np.finfo(float).tiny:
        raise ValueError("No usable power in 1–30 Hz")
    return energy / total


def dataset(per_class, seed, noise_range=(0.2, 1.2)):
    rng = np.random.default_rng(seed)
    rows, labels = [], []
    for label in LABELS:
        for _ in range(per_class):
            _, x = simulate(label, seed=int(rng.integers(0, 2**32)),
                            noise=float(rng.uniform(*noise_range)))
            rows.append(features(x))
            labels.append(label)
    return np.array(rows), np.array(labels)


def score(model, X, y):
    pred = model.predict(X)
    baseline = np.array(LABELS)[np.argmax(X, axis=1)]
    return {"samples": len(y), "accuracy": float(accuracy_score(y, pred)),
            "macro_f1": float(f1_score(y, pred, average="macro")),
            "bandpower_baseline_accuracy": float(accuracy_score(y, baseline)),
            "confusion_matrix": confusion_matrix(y, pred, labels=LABELS).tolist()}


def train_and_evaluate():
    # Separate random streams, independent full signals, no overlapping windows.
    X, y = dataset(100, 2026)
    model = RandomForestClassifier(n_estimators=150, max_depth=6,
                                   min_samples_leaf=2, random_state=42, n_jobs=1)
    model.fit(X, y)
    test_X, test_y = dataset(40, 2027)
    stress_X, stress_y = dataset(40, 2028, (2.5, 4.0))
    report = {"dataset": "synthetic sinusoid mixtures; no human recordings",
              "training_samples": len(y), "labels": LABELS,
              "seeds": {"training": 2026, "test": 2027, "stress": 2028},
              "test": score(model, test_X, test_y),
              "high_noise_stress": score(model, stress_X, stress_y),
              "limits": "Generator labels only. Not evidence of performance on human EEG."}
    return model, report
