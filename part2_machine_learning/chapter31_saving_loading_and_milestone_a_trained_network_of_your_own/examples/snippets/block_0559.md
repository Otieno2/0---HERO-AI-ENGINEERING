# Model card — digits_mlp

- **Task:** classify an 8×8 handwritten digit image (0–9)
- **Input contract:** (n, 64) float array, pixel values 0–16, row-major 8×8
- **Preprocessing:** StandardScaler fitted on the 1,437 training rows (saved beside the weights)
- **Architecture:** Linear(64→64) + ReLU + Linear(64→10); 4,810 parameters; 21 KB
- **Training:** 30 epochs, batch 64, Adam lr 1e-3, seed 0, about 0.8 s in the recorded CPU run; timing varies by machine
- **Held-out performance:** accuracy 0.9694 on 360 rows (11 errors)
- **Per-class recall:** 0.943–1.000; variation is within sampling noise (±0.036 at n=36)
- **Baseline:** majority class scores ~0.10; the logistic-regression baseline scores ~0.967 on this split
- **Known weakness:** trained on 8×8 greyscale digits only. No claim is made about
  photographs, other scripts, rotation, or any input outside 0–16 per pixel.
- **Not for:** anything where an error has a cost — this is a teaching artifact.
- **Reproduce:** `python -m digits.train --seed 0`; versions in requirements.txt
