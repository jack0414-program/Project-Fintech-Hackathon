# Quick Start Guide

## Before You Begin

Make sure you have installed:
- ✅ Python 3.10+ (https://www.python.org/downloads/)
- ✅ Node.js LTS (https://nodejs.org/)

## One-Time Setup

### Option 1: Using Batch Scripts (Windows)

1. Double-click `setup-backend.bat`
2. Double-click `setup-frontend.bat`

### Option 2: Manual Setup

**Backend:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

**Frontend:**
```bash
cd frontend
npm install
```

## Running the App

### Option 1: Using Batch Scripts (Windows)

1. Double-click `run-backend.bat` (keep this window open)
2. Double-click `run-frontend.bat` (in a new window)

### Option 2: Manual Run

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

## Testing on Mobile

1. Install "Expo Go" app on your phone:
   - iOS: App Store
   - Android: Play Store

2. Make sure your phone and computer are on the same WiFi

3. Scan the QR code shown in the terminal

4. The app will load on your phone!

## Default Credentials

You can register a new account or use test credentials if you create them.

## Troubleshooting

**"Python not found"**
- Reinstall Python and check "Add to PATH"
- Try using `py` instead of `python`

**"npm not found"**
- Restart terminal after installing Node.js
- Reinstall Node.js

**Backend won't start**
- Check if port 5000 is available
- Make sure virtual environment is activated

**Frontend won't connect**
- Update API URL in `frontend/src/config/api.js`
- Use your computer's IP address instead of localhost

## Need Help?

Check the full INSTALLATION_GUIDE.md for detailed instructions.
