import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.getenv('JWT_SECRET', 'your-secret-key-change-in-production')
    JWT_REFRESH_SECRET = os.getenv('JWT_REFRESH_SECRET', 'your-refresh-secret-key')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=15)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=7)
    DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'moneymate.db')
    CLIENT_URL = os.getenv('CLIENT_URL', 'http://localhost:8081')
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY', '')
