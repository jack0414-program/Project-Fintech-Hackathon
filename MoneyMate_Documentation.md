# MoneyMate — Full Technical Documentation
> Personal Finance App for Gen Z | React + Node.js + SQLite + Claude AI
> Version: 1.0.0 | Target IDE: Kiro

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Project Structure](#2-project-structure)
3. [Frontend Documentation](#3-frontend-documentation)
4. [Backend Documentation](#4-backend-documentation)
5. [Database Schema (SQLite)](#5-database-schema-sqlite)
6. [API Reference](#6-api-reference)
7. [AI Integration](#7-ai-integration)
8. [Authentication Flow](#8-authentication-flow)
9. [Environment Variables](#9-environment-variables)
10. [Setup & Installation](#10-setup--installation)

---

## 1. Project Overview

**MoneyMate** is a mobile-first personal finance web application built for Indian students and young adults (16–30). It helps users track budgets, set savings goals, learn investing basics, and get AI-powered financial advice.

| Property | Value |
|---|---|
| App Name | MoneyMate |
| Currency | Indian Rupee (₹ INR) |
| Frontend | React (Vite) + Tailwind CSS |
| Backend | Node.js + Express |
| Database | SQLite (via better-sqlite3) |
| AI | Anthropic Claude API |
| Auth | JWT (Access + Refresh Tokens) |
| Mobile Width | max-width: 430px |

---

## 2. Project Structure

```
moneymate/
├── client/                         # React Frontend
│   ├── public/
│   ├── src/
│   │   ├── api/                    # Axios API calls
│   │   │   ├── auth.js
│   │   │   ├── transactions.js
│   │   │   ├── goals.js
│   │   │   ├── chat.js
│   │   │   └── axiosInstance.js
│   │   ├── components/             # Reusable UI components
│   │   │   ├── BottomNav.jsx
│   │   │   ├── GoalCard.jsx
│   │   │   ├── TransactionItem.jsx
│   │   │   ├── TipCard.jsx
│   │   │   ├── BadgeGrid.jsx
│   │   │   └── LoadingSpinner.jsx
│   │   ├── context/                # Global state
│   │   │   ├── AuthContext.jsx
│   │   │   └── AppContext.jsx
│   │   ├── pages/                  # App screens
│   │   │   ├── Onboarding.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Goals.jsx
│   │   │   ├── Learn.jsx
│   │   │   ├── Chat.jsx
│   │   │   └── Profile.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
│
├── server/                         # Node.js Backend
│   ├── db/
│   │   ├── database.js             # SQLite connection
│   │   ├── migrate.js              # Run migrations
│   │   └── migrations/
│   │       └── 001_init.sql        # Initial schema
│   ├── middleware/
│   │   ├── auth.js                 # JWT verify middleware
│   │   └── errorHandler.js
│   ├── routes/
│   │   ├── auth.js                 # /api/auth/*
│   │   ├── transactions.js         # /api/transactions/*
│   │   ├── goals.js                # /api/goals/*
│   │   ├── profile.js              # /api/profile/*
│   │   └── chat.js                 # /api/chat/*
│   ├── services/
│   │   ├── aiService.js            # Claude API calls
│   │   └── xpService.js            # XP & badge logic
│   ├── app.js                      # Express app setup
│   ├── server.js                   # Entry point
│   └── package.json
│
├── .env                            # Root env file
└── README.md
```

---

## 3. Frontend Documentation

### 3.1 Tech Stack

| Package | Version | Purpose |
|---|---|---|
| react | ^18.x | UI framework |
| react-router-dom | ^6.x | Client-side routing |
| tailwindcss | ^3.x | Utility CSS |
| framer-motion | ^10.x | Animations |
| recharts | ^2.x | Charts & graphs |
| lucide-react | latest | Icons |
| axios | ^1.x | HTTP client |
| react-hot-toast | ^2.x | Toast notifications |

### 3.2 Install Frontend

```bash
cd client
npm create vite@latest . -- --template react
npm install react-router-dom tailwindcss framer-motion recharts lucide-react axios react-hot-toast
npx tailwindcss init -p
```

### 3.3 Tailwind Config (`client/tailwind.config.js`)

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        primary:   "#4F46E5",
        success:   "#22C55E",
        accent:    "#A855F7",
        danger:    "#EF4444",
        bgDark:    "#0F0F1A",
        cardDark:  "#1A1A2E",
        textMuted: "#94A3B8",
      },
      fontFamily: {
        sans: ["Inter", "sans-serif"],
      },
    },
  },
  plugins: [],
};
```

### 3.4 Mobile Shell Wrapper (`client/src/App.jsx`)

```jsx
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { Toaster } from "react-hot-toast";
import { AuthProvider } from "./context/AuthContext";
import { AppProvider } from "./context/AppContext";
import BottomNav from "./components/BottomNav";
import Onboarding from "./pages/Onboarding";
import Dashboard from "./pages/Dashboard";
import Goals from "./pages/Goals";
import Learn from "./pages/Learn";
import Chat from "./pages/Chat";
import Profile from "./pages/Profile";
import Login from "./pages/Login";
import Register from "./pages/Register";
import ProtectedRoute from "./components/ProtectedRoute";

export default function App() {
  return (
    <AuthProvider>
      <AppProvider>
        <BrowserRouter>
          {/* Mobile Shell — never exceeds 430px */}
          <div className="max-w-[430px] mx-auto min-h-screen bg-bgDark relative overflow-hidden">
            <Toaster position="top-center" />
            <Routes>
              {/* Public routes */}
              <Route path="/login"      element={<Login />} />
              <Route path="/register"   element={<Register />} />
              <Route path="/onboarding" element={<Onboarding />} />

              {/* Protected routes */}
              <Route element={<ProtectedRoute />}>
                <Route path="/"       element={<Dashboard />} />
                <Route path="/goals"  element={<Goals />} />
                <Route path="/learn"  element={<Learn />} />
                <Route path="/chat"   element={<Chat />} />
                <Route path="/profile" element={<Profile />} />
              </Route>

              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
            <BottomNav />
          </div>
        </BrowserRouter>
      </AppProvider>
    </AuthProvider>
  );
}
```

### 3.5 Axios Instance (`client/src/api/axiosInstance.js`)

```javascript
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:5000/api",
  withCredentials: true,
});

// Attach access token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("accessToken");
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Auto-refresh on 401
api.interceptors.response.use(
  (res) => res,
  async (err) => {
    const original = err.config;
    if (err.response?.status === 401 && !original._retry) {
      original._retry = true;
      try {
        const { data } = await axios.post(
          `${import.meta.env.VITE_API_URL}/auth/refresh`,
          {},
          { withCredentials: true }
        );
        localStorage.setItem("accessToken", data.accessToken);
        original.headers.Authorization = `Bearer ${data.accessToken}`;
        return api(original);
      } catch {
        localStorage.removeItem("accessToken");
        window.location.href = "/login";
      }
    }
    return Promise.reject(err);
  }
);

export default api;
```

### 3.6 Auth Context (`client/src/context/AuthContext.jsx`)

```jsx
import { createContext, useContext, useState, useEffect } from "react";
import api from "../api/axiosInstance";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser]       = useState(null);
  const [loading, setLoading] = useState(true);

  // Check session on mount
  useEffect(() => {
    const token = localStorage.getItem("accessToken");
    if (token) {
      api.get("/auth/me")
        .then(({ data }) => setUser(data.user))
        .catch(() => localStorage.removeItem("accessToken"))
        .finally(() => setLoading(false));
    } else {
      setLoading(false);
    }
  }, []);

  const login = async (email, password) => {
    const { data } = await api.post("/auth/login", { email, password });
    localStorage.setItem("accessToken", data.accessToken);
    setUser(data.user);
    return data.user;
  };

  const register = async (name, email, password) => {
    const { data } = await api.post("/auth/register", { name, email, password });
    localStorage.setItem("accessToken", data.accessToken);
    setUser(data.user);
    return data.user;
  };

  const logout = async () => {
    await api.post("/auth/logout");
    localStorage.removeItem("accessToken");
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => useContext(AuthContext);
```

### 3.7 App Context — Global State (`client/src/context/AppContext.jsx`)

```jsx
import { createContext, useContext, useReducer, useEffect } from "react";
import api from "../api/axiosInstance";

const AppContext = createContext(null);

const initialState = {
  transactions: [],
  goals: [],
  profile: { xp: 0, streak: 0, badges: [] },
  loading: false,
};

function reducer(state, action) {
  switch (action.type) {
    case "SET_TRANSACTIONS": return { ...state, transactions: action.payload };
    case "ADD_TRANSACTION":  return { ...state, transactions: [action.payload, ...state.transactions] };
    case "SET_GOALS":        return { ...state, goals: action.payload };
    case "ADD_GOAL":         return { ...state, goals: [...state.goals, action.payload] };
    case "UPDATE_GOAL":
      return {
        ...state,
        goals: state.goals.map(g => g.id === action.payload.id ? action.payload : g),
      };
    case "SET_PROFILE":  return { ...state, profile: action.payload };
    case "SET_LOADING":  return { ...state, loading: action.payload };
    default: return state;
  }
}

export function AppProvider({ children }) {
  const [state, dispatch] = useReducer(reducer, initialState);

  const fetchAll = async () => {
    dispatch({ type: "SET_LOADING", payload: true });
    try {
      const [txRes, goalRes, profileRes] = await Promise.all([
        api.get("/transactions"),
        api.get("/goals"),
        api.get("/profile"),
      ]);
      dispatch({ type: "SET_TRANSACTIONS", payload: txRes.data.transactions });
      dispatch({ type: "SET_GOALS",        payload: goalRes.data.goals });
      dispatch({ type: "SET_PROFILE",      payload: profileRes.data });
    } finally {
      dispatch({ type: "SET_LOADING", payload: false });
    }
  };

  return (
    <AppContext.Provider value={{ state, dispatch, fetchAll }}>
      {children}
    </AppContext.Provider>
  );
}

export const useApp = () => useContext(AppContext);
```

### 3.8 Protected Route (`client/src/components/ProtectedRoute.jsx`)

```jsx
import { Navigate, Outlet } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function ProtectedRoute() {
  const { user, loading } = useAuth();
  if (loading) return <div className="flex items-center justify-center min-h-screen bg-bgDark text-white">Loading...</div>;
  return user ? <Outlet /> : <Navigate to="/login" replace />;
}
```

---

## 4. Backend Documentation

### 4.1 Tech Stack

| Package | Purpose |
|---|---|
| express | Web framework |
| better-sqlite3 | SQLite driver (sync, fast) |
| bcryptjs | Password hashing |
| jsonwebtoken | JWT tokens |
| cookie-parser | Read refresh token from cookies |
| cors | Cross-origin requests |
| dotenv | Env variable loader |
| @anthropic-ai/sdk | Claude AI SDK |

### 4.2 Install Backend

```bash
cd server
npm init -y
npm install express better-sqlite3 bcryptjs jsonwebtoken cookie-parser cors dotenv @anthropic-ai/sdk
npm install --save-dev nodemon
```

### 4.3 Express App Setup (`server/app.js`)

```javascript
const express      = require("express");
const cors         = require("cors");
const cookieParser = require("cookie-parser");

const authRoutes         = require("./routes/auth");
const transactionRoutes  = require("./routes/transactions");
const goalRoutes         = require("./routes/goals");
const profileRoutes      = require("./routes/profile");
const chatRoutes         = require("./routes/chat");
const errorHandler       = require("./middleware/errorHandler");

const app = express();

app.use(cors({
  origin: process.env.CLIENT_URL || "http://localhost:5173",
  credentials: true,                // allow cookies
}));
app.use(express.json());
app.use(cookieParser());

// Routes
app.use("/api/auth",         authRoutes);
app.use("/api/transactions", transactionRoutes);
app.use("/api/goals",        goalRoutes);
app.use("/api/profile",      profileRoutes);
app.use("/api/chat",         chatRoutes);

// Health check
app.get("/api/health", (req, res) => res.json({ status: "ok" }));

app.use(errorHandler);

module.exports = app;
```

### 4.4 Server Entry Point (`server/server.js`)

```javascript
require("dotenv").config();
const app  = require("./app");
const { initDB } = require("./db/database");

const PORT = process.env.PORT || 5000;

initDB();   // create tables if not exist

app.listen(PORT, () => {
  console.log(`MoneyMate API running on http://localhost:${PORT}`);
});
```

### 4.5 Database Connection (`server/db/database.js`)

```javascript
const Database = require("better-sqlite3");
const path     = require("path");
const fs       = require("fs");

const DB_PATH = path.join(__dirname, "../../moneymate.db");

let db;

function getDB() {
  if (!db) {
    db = new Database(DB_PATH);
    db.pragma("journal_mode = WAL");   // better write performance
    db.pragma("foreign_keys = ON");
  }
  return db;
}

function initDB() {
  const db     = getDB();
  const schema = fs.readFileSync(
    path.join(__dirname, "migrations/001_init.sql"),
    "utf8"
  );
  db.exec(schema);
  console.log("Database initialized.");
}

module.exports = { getDB, initDB };
```

### 4.6 Auth Middleware (`server/middleware/auth.js`)

```javascript
const jwt = require("jsonwebtoken");

module.exports = function authMiddleware(req, res, next) {
  const authHeader = req.headers.authorization;
  if (!authHeader?.startsWith("Bearer ")) {
    return res.status(401).json({ error: "No token provided" });
  }

  const token = authHeader.split(" ")[1];
  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = decoded;    // { id, email, name }
    next();
  } catch (err) {
    return res.status(401).json({ error: "Invalid or expired token" });
  }
};
```

### 4.7 Error Handler (`server/middleware/errorHandler.js`)

```javascript
module.exports = function errorHandler(err, req, res, next) {
  console.error(err.stack);
  const status  = err.status  || 500;
  const message = err.message || "Internal Server Error";
  res.status(status).json({ error: message });
};
```

---

## 5. Database Schema (SQLite)

**File:** `server/db/migrations/001_init.sql`

```sql
-- ─────────────────────────────────────────
-- USERS
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  name          TEXT    NOT NULL,
  email         TEXT    NOT NULL UNIQUE,
  password_hash TEXT    NOT NULL,
  avatar_color  TEXT    DEFAULT '#4F46E5',
  income_range  TEXT,                          -- 'student' | 'part_time' | 'fresher' | 'working'
  primary_goal  TEXT,                          -- 'save' | 'invest' | 'buy' | 'emergency'
  money_habit   TEXT,                          -- 'no_track' | 'notes' | 'spreadsheet' | 'budget'
  xp            INTEGER DEFAULT 0,
  streak        INTEGER DEFAULT 0,
  last_active   TEXT    DEFAULT (date('now')),
  created_at    TEXT    DEFAULT (datetime('now'))
);

-- ─────────────────────────────────────────
-- REFRESH TOKENS
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS refresh_tokens (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  token      TEXT    NOT NULL UNIQUE,
  expires_at TEXT    NOT NULL,
  created_at TEXT    DEFAULT (datetime('now'))
);

-- ─────────────────────────────────────────
-- TRANSACTIONS
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS transactions (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  type       TEXT    NOT NULL CHECK(type IN ('income', 'expense')),
  amount     REAL    NOT NULL CHECK(amount > 0),
  category   TEXT    NOT NULL,                 -- 'food' | 'travel' | 'shopping' | 'salary' | 'other'
  note       TEXT    DEFAULT '',
  date       TEXT    NOT NULL,                 -- ISO date string YYYY-MM-DD
  created_at TEXT    DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_transactions_user ON transactions(user_id);
CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date);

-- ─────────────────────────────────────────
-- GOALS
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS goals (
  id                   INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id              INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  name                 TEXT    NOT NULL,
  emoji                TEXT    DEFAULT '🎯',
  target_amount        REAL    NOT NULL CHECK(target_amount > 0),
  saved_amount         REAL    DEFAULT 0,
  monthly_contribution REAL    DEFAULT 0,
  created_at           TEXT    DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_goals_user ON goals(user_id);

-- ─────────────────────────────────────────
-- BADGES
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS badges (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  badge_key   TEXT    NOT NULL,               -- 'first_budget' | 'saver_week' | 'goal_setter' | 'learner'
  earned_at   TEXT    DEFAULT (datetime('now')),
  UNIQUE(user_id, badge_key)
);

-- ─────────────────────────────────────────
-- CHAT HISTORY
-- ─────────────────────────────────────────
CREATE TABLE IF NOT EXISTS chat_messages (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  role       TEXT    NOT NULL CHECK(role IN ('user', 'assistant')),
  content    TEXT    NOT NULL,
  created_at TEXT    DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_chat_user ON chat_messages(user_id);
```

---

## 6. API Reference

**Base URL:** `http://localhost:5000/api`

All protected routes require the header:
```
Authorization: Bearer <accessToken>
```

---

### 6.1 Auth Routes

#### POST `/auth/register`
Register a new user.

**Request Body:**
```json
{
  "name":     "Aryan Sharma",
  "email":    "aryan@example.com",
  "password": "securePassword123"
}
```

**Response `201`:**
```json
{
  "accessToken": "eyJhbGci...",
  "user": {
    "id":    1,
    "name":  "Aryan Sharma",
    "email": "aryan@example.com",
    "xp":    0,
    "streak": 0
  }
}
```

**Errors:**
| Status | Message |
|---|---|
| 400 | "All fields are required" |
| 409 | "Email already registered" |

**Route Implementation (`server/routes/auth.js`):**
```javascript
const express  = require("express");
const bcrypt   = require("bcryptjs");
const jwt      = require("jsonwebtoken");
const { getDB } = require("../db/database");

const router = express.Router();

// ── Helper ──────────────────────────────────────────────────────
function signAccess(user) {
  return jwt.sign(
    { id: user.id, email: user.email, name: user.name },
    process.env.JWT_SECRET,
    { expiresIn: "15m" }
  );
}

function signRefresh(user) {
  return jwt.sign(
    { id: user.id },
    process.env.JWT_REFRESH_SECRET,
    { expiresIn: "7d" }
  );
}

function saveRefreshToken(userId, token) {
  const db      = getDB();
  const expires = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString();
  db.prepare(
    "INSERT INTO refresh_tokens (user_id, token, expires_at) VALUES (?, ?, ?)"
  ).run(userId, token, expires);
}

// ── POST /auth/register ──────────────────────────────────────────
router.post("/register", async (req, res, next) => {
  try {
    const { name, email, password } = req.body;
    if (!name || !email || !password)
      return res.status(400).json({ error: "All fields are required" });

    const db   = getDB();
    const exists = db.prepare("SELECT id FROM users WHERE email = ?").get(email);
    if (exists) return res.status(409).json({ error: "Email already registered" });

    const hash = await bcrypt.hash(password, 12);
    const result = db.prepare(
      "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)"
    ).run(name, email, hash);

    const user = { id: result.lastInsertRowid, name, email, xp: 0, streak: 0 };

    const accessToken  = signAccess(user);
    const refreshToken = signRefresh(user);
    saveRefreshToken(user.id, refreshToken);

    res.cookie("refreshToken", refreshToken, {
      httpOnly: true, secure: process.env.NODE_ENV === "production",
      sameSite: "strict", maxAge: 7 * 24 * 60 * 60 * 1000,
    });

    res.status(201).json({ accessToken, user });
  } catch (err) { next(err); }
});
```

---

#### POST `/auth/login`
Login with email and password.

**Request Body:**
```json
{
  "email":    "aryan@example.com",
  "password": "securePassword123"
}
```

**Response `200`:**
```json
{
  "accessToken": "eyJhbGci...",
  "user": {
    "id":         1,
    "name":       "Aryan Sharma",
    "email":      "aryan@example.com",
    "xp":         340,
    "streak":     7,
    "income_range": "fresher",
    "primary_goal": "invest"
  }
}
```

**Errors:**
| Status | Message |
|---|---|
| 400 | "Email and password required" |
| 401 | "Invalid credentials" |

**Route Implementation:**
```javascript
// ── POST /auth/login ─────────────────────────────────────────────
router.post("/login", async (req, res, next) => {
  try {
    const { email, password } = req.body;
    if (!email || !password)
      return res.status(400).json({ error: "Email and password required" });

    const db   = getDB();
    const user = db.prepare("SELECT * FROM users WHERE email = ?").get(email);
    if (!user) return res.status(401).json({ error: "Invalid credentials" });

    const match = await bcrypt.compare(password, user.password_hash);
    if (!match) return res.status(401).json({ error: "Invalid credentials" });

    // Update streak
    const today     = new Date().toISOString().split("T")[0];
    const yesterday = new Date(Date.now() - 86400000).toISOString().split("T")[0];
    const newStreak = user.last_active === yesterday ? user.streak + 1
                    : user.last_active === today      ? user.streak
                    : 1;

    db.prepare(
      "UPDATE users SET streak = ?, last_active = ? WHERE id = ?"
    ).run(newStreak, today, user.id);

    const safeUser = {
      id: user.id, name: user.name, email: user.email,
      xp: user.xp, streak: newStreak,
      income_range: user.income_range, primary_goal: user.primary_goal,
    };

    const accessToken  = signAccess(safeUser);
    const refreshToken = signRefresh(safeUser);
    saveRefreshToken(user.id, refreshToken);

    res.cookie("refreshToken", refreshToken, {
      httpOnly: true, secure: process.env.NODE_ENV === "production",
      sameSite: "strict", maxAge: 7 * 24 * 60 * 60 * 1000,
    });

    res.json({ accessToken, user: safeUser });
  } catch (err) { next(err); }
});
```

---

#### POST `/auth/logout`
Invalidate the refresh token and clear the cookie.

**Headers:** `Authorization: Bearer <accessToken>`

**Response `200`:**
```json
{ "message": "Logged out successfully" }
```

**Route Implementation:**
```javascript
// ── POST /auth/logout ────────────────────────────────────────────
router.post("/logout", (req, res, next) => {
  try {
    const token = req.cookies.refreshToken;
    if (token) {
      const db = getDB();
      db.prepare("DELETE FROM refresh_tokens WHERE token = ?").run(token);
    }
    res.clearCookie("refreshToken");
    res.json({ message: "Logged out successfully" });
  } catch (err) { next(err); }
});
```

---

#### POST `/auth/refresh`
Get a new access token using the refresh token cookie.

**Cookie Required:** `refreshToken`

**Response `200`:**
```json
{ "accessToken": "eyJhbGci..." }
```

**Errors:**
| Status | Message |
|---|---|
| 401 | "No refresh token" |
| 403 | "Invalid refresh token" |

**Route Implementation:**
```javascript
// ── POST /auth/refresh ───────────────────────────────────────────
router.post("/refresh", (req, res, next) => {
  try {
    const token = req.cookies.refreshToken;
    if (!token) return res.status(401).json({ error: "No refresh token" });

    const db  = getDB();
    const row = db.prepare(
      "SELECT * FROM refresh_tokens WHERE token = ? AND expires_at > datetime('now')"
    ).get(token);
    if (!row) return res.status(403).json({ error: "Invalid refresh token" });

    const payload = jwt.verify(token, process.env.JWT_REFRESH_SECRET);
    const user    = db.prepare("SELECT * FROM users WHERE id = ?").get(payload.id);
    if (!user) return res.status(403).json({ error: "User not found" });

    const accessToken = signAccess(user);
    res.json({ accessToken });
  } catch (err) { next(err); }
});
```

---

#### GET `/auth/me`
Get the current authenticated user.

**Headers:** `Authorization: Bearer <accessToken>`

**Response `200`:**
```json
{
  "user": {
    "id":           1,
    "name":         "Aryan Sharma",
    "email":        "aryan@example.com",
    "xp":           340,
    "streak":       7,
    "income_range": "fresher",
    "primary_goal": "invest"
  }
}
```

---

### 6.2 Transaction Routes

All routes require: `Authorization: Bearer <accessToken>`

#### GET `/transactions`
Get all transactions for the logged-in user.

**Query Params (optional):**
| Param | Type | Example |
|---|---|---|
| month | string | `2025-03` |
| category | string | `food` |
| type | string | `expense` |
| limit | number | `20` |

**Response `200`:**
```json
{
  "transactions": [
    {
      "id":       1,
      "type":     "expense",
      "amount":   450,
      "category": "food",
      "note":     "Zomato order",
      "date":     "2025-03-20",
      "created_at": "2025-03-20T14:23:00Z"
    }
  ],
  "total_income":  30000,
  "total_expense": 5500
}
```

#### POST `/transactions`
Add a new transaction.

**Request Body:**
```json
{
  "type":     "expense",
  "amount":   450,
  "category": "food",
  "note":     "Zomato dinner",
  "date":     "2025-03-20"
}
```

**Response `201`:**
```json
{
  "transaction": {
    "id":       12,
    "type":     "expense",
    "amount":   450,
    "category": "food",
    "note":     "Zomato dinner",
    "date":     "2025-03-20"
  },
  "xp_earned": 10,
  "new_xp":    350
}
```

**Route Implementation (`server/routes/transactions.js`):**
```javascript
const express    = require("express");
const auth       = require("../middleware/auth");
const { getDB }  = require("../db/database");
const { addXP }  = require("../services/xpService");

const router = express.Router();
router.use(auth);

// GET /transactions
router.get("/", (req, res, next) => {
  try {
    const db       = getDB();
    const { month, category, type, limit = 50 } = req.query;
    let query      = "SELECT * FROM transactions WHERE user_id = ?";
    const params   = [req.user.id];

    if (month) {
      query += " AND strftime('%Y-%m', date) = ?";
      params.push(month);
    }
    if (category) { query += " AND category = ?"; params.push(category); }
    if (type)     { query += " AND type = ?";     params.push(type); }

    query += " ORDER BY date DESC LIMIT ?";
    params.push(Number(limit));

    const transactions = db.prepare(query).all(...params);

    // Totals for current month
    const now  = new Date().toISOString().slice(0, 7);
    const tots = db.prepare(`
      SELECT
        SUM(CASE WHEN type='income'  THEN amount ELSE 0 END) AS total_income,
        SUM(CASE WHEN type='expense' THEN amount ELSE 0 END) AS total_expense
      FROM transactions
      WHERE user_id = ? AND strftime('%Y-%m', date) = ?
    `).get(req.user.id, now);

    res.json({
      transactions,
      total_income:  tots.total_income  || 0,
      total_expense: tots.total_expense || 0,
    });
  } catch (err) { next(err); }
});

// POST /transactions
router.post("/", async (req, res, next) => {
  try {
    const { type, amount, category, note = "", date } = req.body;
    if (!type || !amount || !category || !date)
      return res.status(400).json({ error: "type, amount, category, date required" });
    if (!["income", "expense"].includes(type))
      return res.status(400).json({ error: "type must be income or expense" });

    const db     = getDB();
    const result = db.prepare(
      "INSERT INTO transactions (user_id, type, amount, category, note, date) VALUES (?, ?, ?, ?, ?, ?)"
    ).run(req.user.id, type, amount, category, note, date);

    const transaction = db.prepare(
      "SELECT * FROM transactions WHERE id = ?"
    ).get(result.lastInsertRowid);

    const { new_xp } = addXP(req.user.id, 10); // +10 XP per transaction

    res.status(201).json({ transaction, xp_earned: 10, new_xp });
  } catch (err) { next(err); }
});

// DELETE /transactions/:id
router.delete("/:id", (req, res, next) => {
  try {
    const db  = getDB();
    const row = db.prepare(
      "SELECT * FROM transactions WHERE id = ? AND user_id = ?"
    ).get(req.params.id, req.user.id);
    if (!row) return res.status(404).json({ error: "Transaction not found" });

    db.prepare("DELETE FROM transactions WHERE id = ?").run(req.params.id);
    res.json({ message: "Deleted" });
  } catch (err) { next(err); }
});

module.exports = router;
```

---

### 6.3 Goals Routes

#### GET `/goals`
Get all goals for the user.

**Response `200`:**
```json
{
  "goals": [
    {
      "id":                   1,
      "name":                 "Buy iPhone 15",
      "emoji":                "📱",
      "target_amount":        80000,
      "saved_amount":         32000,
      "monthly_contribution": 5000,
      "progress_percent":     40,
      "months_remaining":     9,
      "created_at":           "2025-01-10T00:00:00Z"
    }
  ]
}
```

#### POST `/goals`
Create a new goal.

**Request Body:**
```json
{
  "name":                 "Goa Trip",
  "emoji":                "🏖️",
  "target_amount":        15000,
  "monthly_contribution": 2000
}
```

**Response `201`:**
```json
{
  "goal": {
    "id":                   2,
    "name":                 "Goa Trip",
    "emoji":                "🏖️",
    "target_amount":        15000,
    "saved_amount":         0,
    "monthly_contribution": 2000,
    "progress_percent":     0,
    "months_remaining":     8
  },
  "xp_earned": 50,
  "new_xp":    390
}
```

#### PATCH `/goals/:id/add`
Add money to a goal's saved amount.

**Request Body:**
```json
{ "amount": 2000 }
```

**Response `200`:**
```json
{
  "goal": {
    "id":               2,
    "saved_amount":     2000,
    "progress_percent": 13
  }
}
```

#### DELETE `/goals/:id`

**Response `200`:**
```json
{ "message": "Goal deleted" }
```

---

### 6.4 Profile Routes

#### GET `/profile`

**Response `200`:**
```json
{
  "id":           1,
  "name":         "Aryan Sharma",
  "email":        "aryan@example.com",
  "xp":           340,
  "streak":       7,
  "income_range": "fresher",
  "primary_goal": "invest",
  "money_habit":  "no_track",
  "badges": [
    { "badge_key": "first_budget", "earned_at": "2025-03-01T10:00:00Z" },
    { "badge_key": "saver_week",   "earned_at": "2025-03-08T10:00:00Z" }
  ]
}
```

#### PATCH `/profile`
Update profile or onboarding data.

**Request Body (all fields optional):**
```json
{
  "name":         "Aryan S.",
  "income_range": "working",
  "primary_goal": "invest",
  "money_habit":  "budget"
}
```

**Response `200`:**
```json
{ "message": "Profile updated", "user": { ... } }
```

---

### 6.5 Chat Routes

#### POST `/chat`
Send a message to the AI advisor.

**Request Body:**
```json
{
  "message": "Where should I invest ₹5,000?",
  "history": [
    { "role": "user",      "content": "Hello" },
    { "role": "assistant", "content": "Hi! I am MoneyMate 🪙" }
  ]
}
```

**Response `200`:**
```json
{
  "reply": "Great question! 🎯 For ₹5,000, I suggest starting a SIP in a large-cap mutual fund. Low risk, expert-managed, and you can begin with just ₹500/month. Try Groww or Zerodha Coin!",
  "tokens_used": 87
}
```

---

## 7. AI Integration

### 7.1 AI Service (`server/services/aiService.js`)

```javascript
const Anthropic = require("@anthropic-ai/sdk");

const client = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

const SYSTEM_PROMPT = `
You are MoneyMate 🪙 — a friendly, encouraging personal finance advisor for Indian students and young adults aged 16–30.

Rules:
- Always use ₹ (Indian Rupees) for amounts
- Keep all replies under 100 words
- Use simple, relatable language — avoid jargon
- Use 1–2 emojis max per reply
- Be encouraging and never judgmental about spending habits
- Give practical, actionable advice specific to India
- When suggesting apps, mention Indian ones (Groww, Zerodha, ET Money, CRED, Paytm)
- Always suggest starting small (SIP from ₹500, saving ₹100/day)
`;

async function getChatReply(userMessage, history = []) {
  // Map history to Anthropic format
  const messages = [
    ...history.map((m) => ({ role: m.role, content: m.content })),
    { role: "user", content: userMessage },
  ];

  const response = await client.messages.create({
    model:      "claude-sonnet-4-20250514",
    max_tokens: 300,
    system:     SYSTEM_PROMPT,
    messages,
  });

  const reply       = response.content[0].text;
  const tokens_used = response.usage.input_tokens + response.usage.output_tokens;

  return { reply, tokens_used };
}

module.exports = { getChatReply };
```

### 7.2 Chat Route (`server/routes/chat.js`)

```javascript
const express         = require("express");
const auth            = require("../middleware/auth");
const { getDB }       = require("../db/database");
const { getChatReply } = require("../services/aiService");

const router = express.Router();
router.use(auth);

router.post("/", async (req, res, next) => {
  try {
    const { message, history = [] } = req.body;
    if (!message?.trim())
      return res.status(400).json({ error: "Message is required" });

    const db = getDB();

    // Save user message
    db.prepare(
      "INSERT INTO chat_messages (user_id, role, content) VALUES (?, 'user', ?)"
    ).run(req.user.id, message);

    const { reply, tokens_used } = await getChatReply(message, history);

    // Save AI reply
    db.prepare(
      "INSERT INTO chat_messages (user_id, role, content) VALUES (?, 'assistant', ?)"
    ).run(req.user.id, reply);

    res.json({ reply, tokens_used });
  } catch (err) { next(err); }
});

// GET last 20 messages for chat history on load
router.get("/history", (req, res, next) => {
  try {
    const db   = getDB();
    const rows = db.prepare(
      "SELECT role, content, created_at FROM chat_messages WHERE user_id = ? ORDER BY created_at DESC LIMIT 20"
    ).all(req.user.id);
    res.json({ messages: rows.reverse() });
  } catch (err) { next(err); }
});

module.exports = router;
```

---

## 8. Authentication Flow

### Full Login → Use App → Logout Flow

```
┌─────────────────────────────────────────────────────┐
│                  REGISTRATION                        │
│                                                      │
│  Client ──POST /auth/register──► Server              │
│         ◄── accessToken (15min) + refreshToken ──   │
│              (refreshToken stored in httpOnly cookie)│
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│              AUTHENTICATED REQUESTS                  │
│                                                      │
│  Client ──Authorization: Bearer <accessToken>──► API │
│         ◄── protected data ──                        │
└─────────────────────────────────────────────────────┘
                        │
               accessToken expires (15min)
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│                TOKEN REFRESH                         │
│                                                      │
│  Axios interceptor catches 401                       │
│  Client ──POST /auth/refresh (cookie auto-sent)──► │
│         ◄── new accessToken ──                       │
│  Original request retried automatically              │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│                    LOGOUT                            │
│                                                      │
│  Client ──POST /auth/logout──► Server                │
│  Server deletes refreshToken from DB                 │
│  Server clears cookie                                │
│  Client removes accessToken from localStorage        │
│  Client redirected to /login                         │
└─────────────────────────────────────────────────────┘
```

### Token Storage Strategy

| Token | Storage | Expiry | Why |
|---|---|---|---|
| Access Token | `localStorage` | 15 minutes | Fast reads, short-lived |
| Refresh Token | `httpOnly cookie` | 7 days | Not accessible by JS (XSS safe) |

---

## 9. Environment Variables

**File: `.env` (in `/server`)**

```env
# Server
PORT=5000
NODE_ENV=development

# JWT
JWT_SECRET=your_super_secret_jwt_key_here_min_32_chars
JWT_REFRESH_SECRET=another_different_refresh_secret_key

# Client URL (for CORS)
CLIENT_URL=http://localhost:5173

# Anthropic
ANTHROPIC_API_KEY=sk-ant-api03-...
```

**File: `.env` (in `/client`)**

```env
VITE_API_URL=http://localhost:5000/api
```

---

## 10. Setup & Installation

### Step 1 — Clone & Install

```bash
# Install backend
cd server
npm install

# Install frontend
cd ../client
npm install
```

### Step 2 — Create `.env` files

Copy the env variables from Section 9 into the correct folders.

### Step 3 — Initialize the Database

```bash
cd server
node -e "require('./db/database').initDB()"
```

This creates `moneymate.db` at the project root and runs `001_init.sql`.

### Step 4 — Run in Development

```bash
# Terminal 1 — Backend
cd server
npx nodemon server.js

# Terminal 2 — Frontend
cd client
npm run dev
```

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:5000/api |
| Health Check | http://localhost:5000/api/health |

### Step 5 — XP Service (`server/services/xpService.js`)

```javascript
const { getDB } = require("../db/database");

const BADGE_RULES = {
  first_budget: (stats) => stats.transaction_count >= 1,
  saver_week:   (stats) => stats.streak >= 7,
  goal_setter:  (stats) => stats.goal_count >= 1,
  learner:      (stats) => stats.xp >= 100,
};

function addXP(userId, amount) {
  const db     = getDB();
  const result = db.prepare(
    "UPDATE users SET xp = xp + ? WHERE id = ? RETURNING xp"
  ).get(amount, userId);

  checkAndAwardBadges(userId);
  return { new_xp: result.xp };
}

function checkAndAwardBadges(userId) {
  const db   = getDB();
  const user = db.prepare("SELECT xp, streak FROM users WHERE id = ?").get(userId);

  const txCount   = db.prepare("SELECT COUNT(*) AS c FROM transactions WHERE user_id = ?").get(userId).c;
  const goalCount = db.prepare("SELECT COUNT(*) AS c FROM goals WHERE user_id = ?").get(userId).c;

  const stats = {
    transaction_count: txCount,
    goal_count:        goalCount,
    streak:            user.streak,
    xp:                user.xp,
  };

  for (const [key, condition] of Object.entries(BADGE_RULES)) {
    if (condition(stats)) {
      db.prepare(
        "INSERT OR IGNORE INTO badges (user_id, badge_key) VALUES (?, ?)"
      ).run(userId, key);
    }
  }
}

module.exports = { addXP };
```

### Step 6 — `package.json` Scripts

**`server/package.json`:**
```json
{
  "name": "moneymate-server",
  "version": "1.0.0",
  "scripts": {
    "start": "node server.js",
    "dev":   "nodemon server.js",
    "db:init": "node -e \"require('./db/database').initDB()\""
  }
}
```

**`client/package.json`:**
```json
{
  "name": "moneymate-client",
  "version": "1.0.0",
  "scripts": {
    "dev":   "vite",
    "build": "vite build",
    "preview": "vite preview"
  }
}
```

---

## Quick Reference Card

| Action | Method | Endpoint | Auth? |
|---|---|---|---|
| Register | POST | `/auth/register` | ❌ |
| Login | POST | `/auth/login` | ❌ |
| Logout | POST | `/auth/logout` | ✅ |
| Refresh Token | POST | `/auth/refresh` | 🍪 cookie |
| Get Current User | GET | `/auth/me` | ✅ |
| List Transactions | GET | `/transactions` | ✅ |
| Add Transaction | POST | `/transactions` | ✅ |
| Delete Transaction | DELETE | `/transactions/:id` | ✅ |
| List Goals | GET | `/goals` | ✅ |
| Create Goal | POST | `/goals` | ✅ |
| Add to Goal | PATCH | `/goals/:id/add` | ✅ |
| Delete Goal | DELETE | `/goals/:id` | ✅ |
| Get Profile | GET | `/profile` | ✅ |
| Update Profile | PATCH | `/profile` | ✅ |
| Chat with AI | POST | `/chat` | ✅ |
| Chat History | GET | `/chat/history` | ✅ |

---

*MoneyMate Documentation v1.0.0 — Built for Kiro IDE*
