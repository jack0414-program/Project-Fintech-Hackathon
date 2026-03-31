# MoneyMate Installation Guide

## Step 1: Download Required Software

### Python (for Backend)
1. Visit: https://www.python.org/downloads/
2. Click "Download Python 3.12.x" (latest version)
3. Run the installer
4. ⚠️ IMPORTANT: Check "Add Python to PATH" during installation
5. Click "Install Now"

### Node.js (for Frontend)
1. Visit: https://nodejs.org/
2. Download the LTS version (recommended)
3. Run the installer
4. Follow the installation wizard (default settings are fine)
5. This will install both Node.js and npm

## Step 2: Verify Installation

Open a NEW terminal/PowerShell window and run:

```bash
python --version
node --version
npm --version
```

You should see version numbers for all three.

## Step 3: Setup Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` file and add your API keys if needed.

## Step 4: Setup Frontend

```bash
cd frontend
npm install
```

## Step 5: Run the Application

### Terminal 1 - Backend:
```bash
cd backend
venv\Scripts\activate
python app.py
```

Backend will run on: http://localhost:5000

### Terminal 2 - Frontend:
```bash
cd frontend
npm start
```

Follow the Expo instructions to run on your device or emulator.

## Troubleshooting

### Python not found
- Make sure you checked "Add Python to PATH" during installation
- Restart your terminal/computer
- Try `py` instead of `python`

### npm not found
- Restart your terminal after Node.js installation
- Check if Node.js is in PATH: `where node`

### Port already in use
- Backend: Change port in `backend/app.py`
- Frontend: Expo will automatically use a different port

## Quick Links

- Python Download: https://www.python.org/downloads/
- Node.js Download: https://nodejs.org/
- Expo Go App (iOS): https://apps.apple.com/app/expo-go/id982107779
- Expo Go App (Android): https://play.google.com/store/apps/details?id=host.exp.exponent
