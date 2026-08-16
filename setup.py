from setuptools import setup, find_packages

setup(
    name="ai-goldprice-forecasting-system",
    version="1.0.0",
    author="Zaheer Abbas Orakzai",
    author_email="zaheerabbas@example.com",
    description="Machine Learning Quantitative Gold Price Forecasting & Macroeconomic Sensitivity Engine",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/ZaheerAbbasOrakzai/AI-GoldPrice-ForecastingSystem-v1.0",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
    python_requires=">=3.9",
    install_requires=[
        "pandas>=2.0.0",
        "numpy>=1.24.0",
        "scikit-learn>=1.3.0",
        "flask>=3.0.0",
        "plotly>=5.18.0",
        "pyyaml>=6.0.1",
    ],
)