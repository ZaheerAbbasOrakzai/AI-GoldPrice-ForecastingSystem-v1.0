"""
Pytest configuration and fixtures for AI-GoldPrice-ForecastingSystem
Author: Zaheer Abbas Orakzai
"""

import pytest
import pandas as pd
import numpy as np


@pytest.fixture
def sample_features_dict():
    return {
        "SPX": 1447.16,
        "USO": 78.47,
        "SLV": 15.18,
        "EUR_USD": 1.47
    }


@pytest.fixture
def sample_dataframe():
    return pd.DataFrame([{
        "SPX": 1447.16,
        "USO": 78.47,
        "SLV": 15.18,
        "EUR/USD": 1.47
    }])


@pytest.fixture
def app_client():
    from src.app import app
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
