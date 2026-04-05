# Smart Weather Intelligence for Farmers

## Overview
AI-powered hyperlocal weather insights, predictions, advisories, and alerts for farmers.

## Features
- Rainfall probability prediction
- Farming advisories via LLM agents
- Extreme weather risk detection
- Alerts via SMS, WhatsApp, Voice (regional languages)
- Smart irrigation scheduling
- Crop protection alerts
- Climate risk prediction

## Quick Setup
1. Fill `.env` with API keys (see .env.example)
2. `python -m venv venv`
3. `venv\\Scripts\\activate`
4. `pip install -r requirements.txt`
5. `python train_models.py` (train ML models)
6. `python main.py` (run demo)

## Technologies
- Weather: OpenWeatherMap
- ML: Prophet, PyTorch
- AI: LangChain + OpenAI/Groq
- Alerts: Twilio (SMS/WhatsApp), gTTS (voice)
- Backend: Flask/Streamlit

## Structure
- `/ml_models/`: Prediction models
- `/backend/`: APIs and agents
- `/alerts/`: Notification systems
- `/data/`: Sample data

