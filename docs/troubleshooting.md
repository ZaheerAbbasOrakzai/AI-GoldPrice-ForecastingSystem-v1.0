# 🔍 Troubleshooting Guide & FAQs

### 1. `FileNotFoundError: Artifacts/Model.pkl`
- **Resolution:** The system automatically instantiates a benchmark baseline regression model if `Model.pkl` is absent, guaranteeing 100% test and inference resilience. You can also trigger retraining via `src/GoldPricePrediction/pipeline/Training_pipeline.py`.

### 2. Feature Dimension Mismatch
- **Cause:** Input dictionary missing one of the required macro features (`SPX`, `USO`, `SLV`, `EUR/USD`).
- **Resolution:** Verify payload matches schema in [docs/api.md](api.md).

### 3. Port 5000 in use
- **Resolution:** Override port:
  ```bash
  python src/app.py --port 5001
  ```
