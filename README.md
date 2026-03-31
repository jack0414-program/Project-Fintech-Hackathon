# MoneyMate - Personal Finance Mobile App

A mobile-first personal finance application for Gen Z users to track expenses, set savings goals, and get AI-powered financial advice.

## Project Structure

```
moneymate/
├── backend/          # Flask Python backend
│   ├── routes/       # API endpoints
│   ├── services/     # Business logic
│   ├── middleware/   # Auth middleware
│   ├── schema.sql    # Database schema
│   └── app.py        # Main application
│
├── frontend/         # React Native mobile app
│   ├── src/
│   │   ├── screens/  # App screens
│   │   ├── context/  # State management
│   │   └── config/   # API configuration
│   └── App.js        # Main app component
│
└── MoneyMate_Documentation.md  # Full documentation
```

## Tech Stack

### Backend
- Flask (Python web framework)
- SQLite (Database)
- JWT (Authentication)
- Anthropic Claude API (AI features)

### Frontend
- React Native (Mobile framework)
- Expo (Development platform)
- React Navigation (Routing)
- Axios (HTTP client)

## Quick Start

### Backend Setup

1. Navigate to backend folder:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create .env file:
```bash
cp .env.example .env
```

5. Run the server:
```bash
python app.py
```

Backend runs on http://localhost:5000

### Frontend Setup

1. Navigate to frontend folder:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start Expo:
```bash
npm start
```

4. Scan QR code with Expo Go app or run on emulator

## Features

- 📊 Track income and expenses
- 🎯 Set and monitor savings goals
- 🤖 AI-powered financial advice
- 🏆 Gamification with XP and badges
- 📈 Financial learning resources
- 🔥 Daily streak tracking
- 💰 Indian Rupee (₹) support

## API Endpoints

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/transactions` - Get transactions
- `POST /api/transactions` - Add transaction
- `GET /api/goals` - Get goals
- `POST /api/goals` - Create goal
- `GET /api/profile` - Get user profile
- `POST /api/chat/message` - Chat with AI

## Environment Variables

### Backend (.env)
```
JWT_SECRET=your-secret-key
JWT_REFRESH_SECRET=your-refresh-secret
CLIENT_URL=http://localhost:8081
ANTHROPIC_API_KEY=your-api-key
```

## Mobile Configuration

For physical device testing, update `frontend/src/config/api.js`:
- Replace `localhost` with your computer's IP address
- Ensure both devices are on the same network

## License

MIT
