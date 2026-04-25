# Hey! Here's How to Open MoneyMate 👋

## The Problem You're Seeing

"Error connecting to server" or "localhost refused to connect" means the app's servers aren't running yet.

## The Solution (Super Easy!)

You need to run TWO files before opening the app:

### Step 1: Start Backend
1. Find the file called `run-backend.bat`
2. Double-click it
3. A black window opens - **don't close it!**
4. Wait until you see "Running on http://127.0.0.1:5000"

### Step 2: Start Frontend  
1. Find the file called `run-web-frontend.bat`
2. Double-click it
3. Another black window opens - **don't close this one either!**
4. Wait until you see "Running at http://localhost:8000"

### Step 3: Open Browser
1. Open your web browser (Chrome, Firefox, Edge, whatever)
2. Go to: `http://localhost:8000`
3. Login with:
   - Email: `demo@moneymate.com`
   - Password: `demo123`

## That's It! 🎉

Both black windows need to stay open while you use the app. When you're done, you can close them.

---

## First Time? Do This First

If this is your first time opening the app:

1. Double-click `check-setup.bat` first
2. It will check if you have Python installed
3. If not, it will tell you where to get it

---

## Still Not Working?

Check these files in the project folder:
- `FRIEND_GUIDE.txt` - Visual guide with boxes and arrows
- `START_HERE.md` - Detailed instructions
- `TROUBLESHOOTING.md` - Solutions to common problems

Or run `test-backend.bat` to check if the backend is working.

---

## Quick Checklist

- [ ] Python is installed on your computer
- [ ] You ran `run-backend.bat` (black window is open)
- [ ] You ran `run-web-frontend.bat` (another black window is open)
- [ ] You went to `http://localhost:8000` in your browser
- [ ] Both windows are still open (didn't close them)

If you checked all these and it still doesn't work, let me know what error message you see!

---

**Remember:** The two black windows are the servers. They need to stay open! 🖥️
