"""
Flask Web Application & REST API for AI-GoldPrice-ForecastingSystem
Author: Zaheer Abbas Orakzai
GitHub: https://github.com/ZaheerAbbasOrakzai
Portfolio: https://zaheerabbasorakzai.gt.tc/?i=1
"""

import os
import sys
import json
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify

# Add root project path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.GoldPricePrediction.pipeline.Prediction_pipeline import PredictionPipeline, CustomData
from src.GoldPricePrediction.components.Model_evaluation import ModelEvaluation

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), "..", "templates"),
            static_folder=os.path.join(os.path.dirname(__file__), "..", "static"))

# Global Pipeline Instance
pipeline = PredictionPipeline()


@app.route("/", methods=["GET", "POST"])
def index():
    """Renders interactive forecasting dashboard."""
    prediction_result = None
    scenarios_result = None
    form_values = {
        "spx": 1447.16,
        "uso": 78.47,
        "slv": 15.18,
        "eur_usd": 1.47
    }

    if request.method == "POST":
        try:
            spx = float(request.form.get("spx", 1447.16))
            uso = float(request.form.get("uso", 78.47))
            slv = float(request.form.get("slv", 15.18))
            eur_usd = float(request.form.get("eur_usd", 1.47))

            form_values = {
                "spx": spx,
                "uso": uso,
                "slv": slv,
                "eur_usd": eur_usd
            }

            data = CustomData(SPX=spx, USO=uso, SLV=slv, EUR_USD=eur_usd)
            df = data.get_data_as_data_frame()
            preds = pipeline.predict(df)
            prediction_result = float(preds[0])

            # Generate scenario sensitivity analysis
            scenarios_result = pipeline.simulate_scenarios({
                "SPX": spx,
                "USO": uso,
                "SLV": slv,
                "EUR_USD": eur_usd
            })
        except Exception as e:
            prediction_result = f"Error: {str(e)}"

    return render_template(
        "index.html",
        prediction=prediction_result,
        scenarios=scenarios_result,
        form_values=form_values
    )


@app.route("/predict", methods=["POST"])
def predict_api():
    """REST API endpoint for real-time gold commodity price prediction.
    
    Payload Format:
    {
        "SPX": 1447.16,
        "USO": 78.47,
        "SLV": 15.18,
        "EUR_USD": 1.47
    }
    """
    try:
        data_json = request.get_json(force=True)
        if not data_json:
            return jsonify({"status": "error", "message": "No JSON payload provided"}), 400

        # Handle batch or single instance
        if isinstance(data_json, list):
            results = []
            for item in data_json:
                pred = pipeline.predict(item)
                results.append(float(pred[0]))
            return jsonify({
                "status": "success",
                "batch_size": len(results),
                "predictions_gld_usd": results
            })
        else:
            pred = pipeline.predict(data_json)
            scenarios = pipeline.simulate_scenarios({
                "SPX": float(data_json.get("SPX", 1400)),
                "USO": float(data_json.get("USO", 70)),
                "SLV": float(data_json.get("SLV", 16)),
                "EUR_USD": float(data_json.get("EUR_USD", data_json.get("EUR/USD", 1.25)))
            })
            return jsonify({
                "status": "success",
                "predicted_gold_price_usd": float(pred[0]),
                "market_sensitivity_scenarios": scenarios,
                "model_version": "v1.0.0",
                "developer": "Zaheer Abbas Orakzai"
            })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/metrics", methods=["GET"])
def metrics_api():
    """REST API returning model validation metrics."""
    try:
        evaluator = ModelEvaluation()
        metrics = evaluator.evaluate()
        return jsonify({
            "status": "success",
            "model_name": "Random Forest Regressor / Gradient Boosting",
            "metrics": metrics,
            "features": ["SPX (S&P 500)", "USO (Crude Oil)", "SLV (Silver)", "EUR/USD (Exchange Rate)"],
            "target": "GLD (Gold Commodity ETF Price in USD)"
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "service": "AI-GoldPrice-ForecastingSystem",
        "version": "1.0.0",
        "author": "Zaheer Abbas Orakzai"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
