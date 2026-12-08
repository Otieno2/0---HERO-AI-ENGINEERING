# digits/predict.py
from __future__ import annotations

import numpy as np
import torch
import torch.nn as nn


class DigitClassifier:
    """Loads weights + scaler and applies the training-time preprocessing."""

    def __init__(self, weights: str, scaler):
        self.scaler = scaler
        self.model = nn.Sequential(
            nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10)
        )
        self.model.load_state_dict(torch.load(weights, weights_only=True))
        self.model.eval()

    def predict(self, pixels: np.ndarray) -> np.ndarray:
        """pixels: (n, 64) raw 0–16 values. Returns class indices."""
        pixels = np.asarray(pixels, dtype=np.float32)
        if pixels.ndim != 2 or pixels.shape[1] != 64:
            raise ValueError(f"expected (n, 64) pixels, got {pixels.shape}")
        scaled = self.scaler.transform(pixels)
        with torch.no_grad():
            logits = self.model(torch.tensor(scaled, dtype=torch.float32))
        return logits.argmax(dim=1).numpy()
