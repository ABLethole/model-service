# Model Service — Intent Classification API

This is a lightweight machine learning microservice built with **Flask** and **Scikit-learn**. It predicts the intent behind user messages (e.g., support, pricing, human agent) and is designed to integrate with the [RatherChat](https://rather.chat) platform or any other chatbot system.

---
## Features

- Trains and saves a simple intent classification model
- Loads existing model on startup, or retrains if not found
- Exposes a `/predict` HTTP endpoint for real-time intent classification
- Easy to containerize using Docker
- Lightweight and production-ready

---

## Tech Stack

- Python 3.11+
- Flask
- scikit-learn
- joblib
- Docker (optional)


