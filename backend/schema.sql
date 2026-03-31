-- USERS
CREATE TABLE IF NOT EXISTS users (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  name          TEXT    NOT NULL,
  email         TEXT    NOT NULL UNIQUE,
  password_hash TEXT    NOT NULL,
  avatar_color  TEXT    DEFAULT '#4F46E5',
  income_range  TEXT,
  primary_goal  TEXT,
  money_habit   TEXT,
  xp            INTEGER DEFAULT 0,
  streak        INTEGER DEFAULT 0,
  last_active   TEXT    DEFAULT (date('now')),
  created_at    TEXT    DEFAULT (datetime('now'))
);

-- REFRESH TOKENS
CREATE TABLE IF NOT EXISTS refresh_tokens (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  token      TEXT    NOT NULL UNIQUE,
  expires_at TEXT    NOT NULL,
  created_at TEXT    DEFAULT (datetime('now'))
);

-- TRANSACTIONS
CREATE TABLE IF NOT EXISTS transactions (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  type       TEXT    NOT NULL CHECK(type IN ('income', 'expense')),
  amount     REAL    NOT NULL CHECK(amount > 0),
  category   TEXT    NOT NULL,
  note       TEXT    DEFAULT '',
  date       TEXT    NOT NULL,
  created_at TEXT    DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_transactions_user ON transactions(user_id);
CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date);

-- GOALS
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

-- BADGES
CREATE TABLE IF NOT EXISTS badges (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id     INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  badge_key   TEXT    NOT NULL,
  earned_at   TEXT    DEFAULT (datetime('now')),
  UNIQUE(user_id, badge_key)
);

-- CHAT HISTORY
CREATE TABLE IF NOT EXISTS chat_messages (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  role       TEXT    NOT NULL CHECK(role IN ('user', 'assistant')),
  content    TEXT    NOT NULL,
  created_at TEXT    DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_chat_user ON chat_messages(user_id);
