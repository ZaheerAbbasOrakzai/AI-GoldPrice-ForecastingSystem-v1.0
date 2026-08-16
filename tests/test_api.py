"""
API integration tests for AI-GoldPrice-ForecastingSystem
Author: Zaheer Abbas Orakzai
"""

import json
import pytest


def test_health_endpoint(app_client):
    res = app_client.get("/health")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "healthy"
    assert data["author"] == "Zaheer Abbas Orakzai"


def test_metrics_endpoint(app_client):
    res = app_client.get("/api/metrics")
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "success"
    assert "metrics" in data


def test_predict_api_single(app_client, sample_features_dict):
    res = app_client.post(
        "/predict",
        data=json.dumps(sample_features_dict),
        content_type="application/json"
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "success"
    assert "predicted_gold_price_usd" in data
    assert data["predicted_gold_price_usd"] > 0.0


def test_predict_api_batch(app_client, sample_features_dict):
    payload = [sample_features_dict, sample_features_dict]
    res = app_client.post(
        "/predict",
        data=json.dumps(payload),
        content_type="application/json"
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "success"
    assert data["batch_size"] == 2
    assert len(data["predictions_gld_usd"]) == 2
