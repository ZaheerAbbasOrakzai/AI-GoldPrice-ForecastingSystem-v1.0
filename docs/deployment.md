# 🚀 Deployment Guide

This document details containerized deployment for **AI-GoldPrice-ForecastingSystem**.

---

## 🐳 Docker Containerization

### 1. Build Docker Image
```bash
docker build -t ai-goldprice-forecast:v1.0 .
```

### 2. Run Container
```bash
docker run -d -p 5000:5000 --name goldprice-app ai-goldprice-forecast:v1.0
```
Application will be accessible on `http://localhost:5000`.

---

## ☁️ Production WSGI with Gunicorn
For Linux cloud servers (AWS EC2, DigitalOcean, Heroku):
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 src.app:app
```
