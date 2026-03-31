# MoneyMate Web Frontend

Simple HTML/CSS/JavaScript frontend for MoneyMate.

## How to Run

1. Make sure the backend is running on http://localhost:5000

2. Open `index.html` in your browser, or use a simple HTTP server:

### Option 1: Direct File
Simply double-click `index.html` to open in browser

### Option 2: Python HTTP Server
```bash
cd frontend-web
python -m http.server 8000
```
Then open http://localhost:8000

### Option 3: Node.js HTTP Server
```bash
cd frontend-web
npx http-server -p 8000
```
Then open http://localhost:8000

## Features

- ✅ User Registration & Login
- ✅ Dashboard with balance and transactions
- ✅ Add income/expense transactions
- ✅ Create and track savings goals
- ✅ View profile with XP and streak
- ✅ Learn section with financial tips
- ✅ Mobile-responsive design (max-width: 430px)

## API Connection

The app connects to the Flask backend at `http://localhost:5000/api`

Make sure CORS is enabled in the backend for the frontend to work properly.
