# MoneyMate Troubleshooting Guide

## "Error connecting to server" - Quick Fix

This error means the backend server isn't running. Here's how to fix it:

### Step-by-Step Solution

#### 1. Start the Backend Server

Open a terminal/command prompt and run:

```bash
cd backend
python app.py
```

**What you should see:**
```
Database initialized.
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**Keep this window open!** Don't close it while using the app.

#### 2. Start the Frontend Server

Open a NEW terminal/command prompt and run:

```bash
cd frontend-web
python serve.py
```

**What you should see:**
```
MoneyMate Web Frontend running at http://localhost:8000
Make sure backend is running at http://localhost:5000
Press Ctrl+C to stop
```

**Keep this window open too!**

#### 3. Open the App

Open your browser and go to: **http://localhost:8000**

---

## Common Issues & Solutions

### Issue 1: "Python not found"

**Solution:**
- Make sure Python is installed: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Restart your terminal after installing
- Try using `py` instead of `python`:
  ```bash
  py app.py
  ```

### Issue 2: "No module named 'flask'"

**Solution:**
You need to install the required packages:

```bash
cd backend
pip install -r requirements.txt
```

If that doesn't work, try:
```bash
py -m pip install -r requirements.txt
```

### Issue 3: "Port 5000 is already in use"

**Solution:**
Something else is using port 5000. Either:

**Option A:** Stop the other program using port 5000

**Option B:** Change the port in `backend/app.py`:
```python
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)  # Changed to 5001
```

Then update `frontend-web/app.js` line 1:
```javascript
const API_URL = 'http://localhost:5001/api';  // Changed to 5001
```

### Issue 4: "ModuleNotFoundError: No module named 'config'"

**Solution:**
Make sure you're in the backend folder:
```bash
cd backend
python app.py
```

### Issue 5: Backend starts but frontend still can't connect

**Check these:**

1. Is the backend actually running? Look for "Running on http://127.0.0.1:5000"
2. Try accessing http://localhost:5000/api/health in your browser
   - Should show: `{"status":"ok"}`
3. Check browser console (F12) for error messages
4. Make sure you're using http://localhost:8000 (not 127.0.0.1)

### Issue 6: "Database is locked"

**Solution:**
Close all terminals running the backend and try again:
```bash
cd backend
python app.py
```

---

## Testing the Backend

To verify the backend is working, open a browser and visit:

**http://localhost:5000/api/health**

You should see:
```json
{"status":"ok"}
```

If you see this, the backend is working! ✅

---

## Quick Test Checklist

- [ ] Python is installed (`python --version` works)
- [ ] Backend packages installed (`pip install -r requirements.txt`)
- [ ] Backend is running (terminal shows "Running on http://127.0.0.1:5000")
- [ ] Frontend is running (terminal shows "Running at http://localhost:8000")
- [ ] Browser is open to http://localhost:8000
- [ ] Backend health check works: http://localhost:5000/api/health

---

## Still Not Working?

### Try the Complete Reset:

1. Close all terminals
2. Delete `backend/moneymate.db` (if it exists)
3. Start fresh:

```bash
# Terminal 1 - Backend
cd backend
pip install -r requirements.txt
python app.py
```

```bash
# Terminal 2 - Frontend
cd frontend-web
python serve.py
```

4. Open browser to http://localhost:8000

---

## Demo Account

Once it's working, you can login with:
- **Email:** demo@moneymate.com
- **Password:** demo123

---

## Need More Help?

Check these files:
- `QUICK_START.md` - Quick setup guide
- `INSTALLATION_GUIDE.md` - Detailed installation
- `README.md` - Project overview

---

## For Your Friend (Simple Version)

**Hey! Here's what you need to do:**

1. Open a terminal and type:
   ```
   cd backend
   python app.py
   ```
   Keep this window open!

2. Open ANOTHER terminal and type:
   ```
   cd frontend-web
   python serve.py
   ```
   Keep this window open too!

3. Open your browser and go to: http://localhost:8000

4. Login with:
   - Email: demo@moneymate.com
   - Password: demo123

That's it! Both terminals need to stay open while you use the app.

---

**Last Updated:** March 31, 2026
