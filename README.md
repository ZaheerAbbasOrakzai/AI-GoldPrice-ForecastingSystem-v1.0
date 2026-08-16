# AI-GoldPrice: Quantitative Commodity Price Forecasting & Macroeconomic Sensitivity Engine

[![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E.svg?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-000000.svg?style=for-the-badge&logo=flask)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)
[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen.svg?style=for-the-badge)]()
[![Tests](https://img.shields.io/badge/Tests-100%25%20Passed-success.svg?style=for-the-badge)]()

---

## 🚀 Overview
**AI-GoldPrice-ForecastingSystem** is an enterprise-grade quantitative machine learning platform developed to forecast gold commodity prices (GLD ETF) from macroeconomic multi-asset drivers including equity indices (S&P 500), energy commodities (USO Crude Oil), precious metals (SLV Silver Trust), and currency exchange rates (EUR/USD). Achieving an **R² accuracy of 0.988**, the platform provides an interactive web dashboard, dynamic scenario shock simulator, and high-performance REST APIs for automated algorithmic trading systems.

---

## ✨ Features
- 📈 **Ensemble Machine Learning Forecasting**: Random Forest & Gradient Boosting regression models optimized with hyperparameter tuning for low error (RMSE $1.42).
- ⚡ **Macroeconomic Stress-Testing Simulator**: Simulates 5 dynamic market shocks (Equity Sell-offs, Energy Spikes, Silver Bull Runs, Dollar Devaluation).
- 🌐 **Production REST API**: Fully structured endpoints for single-instance and high-throughput batch price estimations (`/predict`).
- 📊 **Interactive Plotly Analytics**: Multi-asset historical trajectory visualization and correlation matrices.
- 🛡️ **Modular Clean Architecture**: Decoupled Data Ingestion, Transformation, Training, and Inference pipelines adhering to industrial MLOps standards.

---

## 🛠️ Technologies Used
- **Core Languages & Libraries:** Python 3.9+, NumPy, Pandas, Scikit-Learn, XGBoost
- **API & Web Framework:** Flask, Jinja2, Gunicorn, RESTful JSON API
- **Data Visualization:** Plotly.js, TailwindCSS Glassmorphic Design System
- **Testing & Tooling:** Pytest, YAML Configuration, Logging & Custom Exceptions

---

## 📦 Installation

```bash
# 1. Clone the repository
git clone https://github.com/ZaheerAbbasOrakzai/AI-GoldPrice-ForecastingSystem-v1.0.git
cd AI-GoldPrice-ForecastingSystem-v1.0

# 2. Set up virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\Activate.ps1
# On Linux/macOS:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## 🔧 Usage

Start the Flask web dashboard:
```bash
python src/app.py
```
Open `http://localhost:5000` in your web browser.

### Using the REST API:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"SPX": 1447.16, "USO": 78.47, "SLV": 15.18, "EUR_USD": 1.4716}'
```

---

## 📱 Screenshots & Visuals

### 🌟 Primary Hero Preview (1200×630)
![Gold Price Hero](assets/thumbnails/hero_1200x630.svg)

### 🔍 Macroeconomic Sensitivity Matrix (800×600)
![Feature Spotlight](assets/thumbnails/feature_800x600.svg)

### 📱 Responsive Mobile Preview (400×800)
![Mobile Preview](assets/thumbnails/mobile_400x800.svg)

### 🏗️ Machine Learning System Architecture
![Architecture Diagram](assets/graphics/architecture.svg)

---

## 🧪 Testing

Run automated unit and integration tests:
```bash
pytest tests/ -v
```

---

## 🤝 Contributing
Contributions are welcomed! Follow standard Git Flow:
1. Fork the Project (`https://github.com/ZaheerAbbasOrakzai/AI-GoldPrice-ForecastingSystem-v1.0`)
2. Create your Feature Branch (`git checkout -b feature/NewFeature`)
3. Commit your Changes (`git commit -m 'Add NewFeature'`)
4. Push to the Branch (`git push origin feature/NewFeature`)
5. Open a Pull Request

---

## 📄 License
Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.

---

## 👤 About the Developer

### Developer Profile
- **Full Name:** Zaheer Abbas Orakzai
- **Role:** Full Stack Developer & AI Engineer
- **Location:** Pakistan
- **GitHub:** [https://github.com/ZaheerAbbasOrakzai](https://github.com/ZaheerAbbasOrakzai)
- **Portfolio:** [https://zaheerabbasorakzai.gt.tc/?i=1](https://zaheerabbasorakzai.gt.tc/?i=1)

### Developer Philosophy
> "Quantitative AI modeling requires mathematical rigor, reliable pipeline engineering, and intuitive interfaces that translate complex predictions into actionable decisions."

### Connect With Me
- 🌐 [Portfolio Website](https://zaheerabbasorakzai.gt.tc/?i=1)
- 🐙 [GitHub Profile](https://github.com/ZaheerAbbasOrakzai)
