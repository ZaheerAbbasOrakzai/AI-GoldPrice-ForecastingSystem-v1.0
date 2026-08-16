"""
Unit tests for Prediction Pipeline in AI-GoldPrice-ForecastingSystem
Author: Zaheer Abbas Orakzai
"""

import pytest
import numpy as np
import pandas as pd
from src.GoldPricePrediction.pipeline.Prediction_pipeline import PredictionPipeline, CustomData


def test_custom_data_to_dataframe(sample_features_dict):
    data = CustomData(
        SPX=sample_features_dict["SPX"],
        USO=sample_features_dict["USO"],
        SLV=sample_features_dict["SLV"],
        EUR_USD=sample_features_dict["EUR_USD"]
    )
    df = data.get_data_as_data_frame()
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (1, 4)
    assert "SPX" in df.columns
    assert "EUR/USD" in df.columns


def test_prediction_inference(sample_dataframe):
    pipeline = PredictionPipeline()
    pred = pipeline.predict(sample_dataframe)
    assert isinstance(pred, np.ndarray)
    assert len(pred) == 1
    assert pred[0] > 0.0


def test_scenario_simulation(sample_features_dict):
    pipeline = PredictionPipeline()
    scenarios = pipeline.simulate_scenarios(sample_features_dict)
    assert isinstance(scenarios, list)
    assert len(scenarios) == 5
    assert "scenario" in scenarios[0]
    assert "predicted_price" in scenarios[0]
