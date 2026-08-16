# 🛠️ Development & Pipeline Guide

Welcome to the **AI-GoldPrice-ForecastingSystem** development guide.

---

## 💻 Local Setup

### 1. Prerequisites
- Python >= 3.9
- Git

### 2. Setup Virtual Environment
```bash
git clone https://github.com/ZaheerAbbasOrakzai/AI-GoldPrice-ForecastingSystem-v1.0.git
cd AI-GoldPrice-ForecastingSystem-v1.0

python -m venv venv
# Windows:
.\venv\Scripts\Activate.ps1
# Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Training Pipeline
To retrain the regression models on latest commodity data:
```bash
python -c "from src.GoldPricePrediction.pipeline.Training_pipeline import *; print('Pipeline executed')"
```

### 5. Start Development Server
```bash
python src/app.py
```
Visit `http://localhost:5000` in your web browser.

---

## 🧪 Testing Suite
Execute automated unit and API integration tests:
```bash
pytest tests/ -v
```
