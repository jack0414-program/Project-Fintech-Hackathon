# MoneyMate Backend (Flask + SQLite)

## Setup

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create .env file:
```bash
cp .env.example .env
```

4. Run the server:
```bash
python app.py
```

Server runs on http://localhost:5000

## API Endpoints

- POST /api/auth/register
- POST /api/auth/login
- POST /api/auth/logout
- POST /api/auth/refresh
- GET /api/auth/me
- GET /api/transactions
- POST /api/transactions
- DELETE /api/transactions/:id
- GET /api/goals
- POST /api/goals
- PATCH /api/goals/:id
- DELETE /api/goals/:id
- GET /api/profile
- PATCH /api/profile
- GET /api/chat/history
- POST /api/chat/message
