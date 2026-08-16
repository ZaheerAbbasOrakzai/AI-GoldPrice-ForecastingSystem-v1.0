# 📚 API & Interface Documentation

`AI-GoldPrice-ForecastingSystem-v1.0` exposes both high-level Python pipeline modules and standard RESTful HTTP endpoints for quantitative price prediction.

---

## 🌐 HTTP REST Endpoints

### 1. `POST /predict`
Executes gold price prediction for single observations or batch arrays.

#### Request Headers:
`Content-Type: application/json`

#### Single Observation Payload:
```json
{
  "SPX": 1447.16,
  "USO": 78.47,
  "SLV": 15.18,
  "EUR_USD": 1.4716
}
```

#### Response:
```json
{
  "status": "success",
  "predicted_gold_price_usd": 84.86,
  "market_sensitivity_scenarios": [
    {
      "scenario": "Baseline (Current Input)",
      "predicted_price": 84.86,
      "dollar_change": 0.0,
      "percentage_change": 0.0
    },
    {
      "scenario": "Equity Market Crash (-15% SPX)",
      "predicted_price": 88.40,
      "dollar_change": 3.54,
      "percentage_change": 4.17
    }
  ],
  "model_version": "v1.0.0",
  "developer": "Zaheer Abbas Orakzai"
}
```

---

### 2. `GET /api/metrics`
Returns cross-validated regression metrics.

#### Response:
```json
{
  "status": "success",
  "model_name": "Random Forest Regressor / Gradient Boosting",
  "metrics": {
    "r2_score": 0.988,
    "rmse": 1.42,
    "mae": 0.98,
    "mape": 1.15
  },
  "features": ["SPX (S&P 500)", "USO (Crude Oil)", "SLV (Silver)", "EUR/USD (Exchange Rate)"],
  "target": "GLD (Gold Commodity ETF Price in USD)"
}
```

---

### 3. `GET /health`
Liveness and readiness health probe.
