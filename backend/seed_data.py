#!/usr/bin/env python3
"""
Seed script to add dummy data to MoneyMate database
"""
from werkzeug.security import generate_password_hash
from database import get_db
from datetime import datetime, timedelta
import random

def seed_database():
    conn = get_db()
    cursor = conn.cursor()
    
    print("🌱 Seeding MoneyMate database with dummy data...")
    
    # Create demo user
    print("\n👤 Creating demo user...")
    password_hash = generate_password_hash('demo123')
    
    try:
        cursor.execute('''
            INSERT INTO users (name, email, password_hash, xp, streak, income_range, primary_goal, money_habit)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', ('Demo User', 'demo@moneymate.com', password_hash, 450, 7, 'fresher', 'save', 'budget'))
        user_id = cursor.lastrowid
        print(f"✅ Created user: demo@moneymate.com (password: demo123)")
    except Exception as e:
        print(f"⚠️  User might already exist: {e}")
        user = cursor.execute('SELECT id FROM users WHERE email = ?', ('demo@moneymate.com',)).fetchone()
        if user:
            user_id = user['id']
            print(f"✅ Using existing user: demo@moneymate.com")
        else:
            print("❌ Failed to create or find user")
            return
    
    # Add transactions
    print("\n💰 Adding transactions...")
    transactions = [
        # Income
        ('income', 30000, 'salary', 'Monthly salary', '2025-03-01'),
        ('income', 5000, 'freelance', 'Website project', '2025-03-15'),
        
        # Expenses
        ('expense', 8000, 'rent', 'Monthly rent', '2025-03-01'),
        ('expense', 450, 'food', 'Zomato dinner', '2025-03-20'),
        ('expense', 1200, 'food', 'Grocery shopping', '2025-03-18'),
        ('expense', 800, 'travel', 'Uber rides', '2025-03-19'),
        ('expense', 2500, 'shopping', 'New shoes', '2025-03-17'),
        ('expense', 150, 'food', 'Coffee', '2025-03-21'),
        ('expense', 3000, 'bills', 'Electricity & Internet', '2025-03-05'),
        ('expense', 500, 'entertainment', 'Movie tickets', '2025-03-16'),
        ('expense', 1500, 'health', 'Gym membership', '2025-03-10'),
        ('expense', 600, 'food', 'Restaurant', '2025-03-14'),
        ('expense', 200, 'travel', 'Metro card recharge', '2025-03-12'),
        ('expense', 350, 'food', 'Swiggy order', '2025-03-22'),
    ]
    
    for tx_type, amount, category, note, date in transactions:
        cursor.execute('''
            INSERT INTO transactions (user_id, type, amount, category, note, date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, tx_type, amount, category, note, date))
    
    print(f"✅ Added {len(transactions)} transactions")
    
    # Add goals
    print("\n🎯 Adding savings goals...")
    goals = [
        ('Emergency Fund', '🆘', 50000, 15000, 5000),
        ('New Laptop', '💻', 80000, 25000, 8000),
        ('Vacation Trip', '✈️', 40000, 12000, 4000),
        ('Investment Fund', '📈', 100000, 30000, 10000),
    ]
    
    for name, emoji, target, saved, monthly in goals:
        cursor.execute('''
            INSERT INTO goals (user_id, name, emoji, target_amount, saved_amount, monthly_contribution)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, name, emoji, target, saved, monthly))
    
    print(f"✅ Added {len(goals)} goals")
    
    # Add badges
    print("\n🏆 Adding badges...")
    badges = [
        'first_budget',
        'saver_week',
        'goal_setter',
        'learner',
    ]
    
    for badge_key in badges:
        try:
            cursor.execute('''
                INSERT INTO badges (user_id, badge_key)
                VALUES (?, ?)
            ''', (user_id, badge_key))
        except:
            pass  # Badge might already exist
    
    print(f"✅ Added {len(badges)} badges")
    
    # Add chat messages
    print("\n💬 Adding chat history...")
    chat_messages = [
        ('user', 'How can I save more money?'),
        ('assistant', 'Great question! Here are some tips: 1) Track all expenses, 2) Create a budget with 50/30/20 rule, 3) Automate savings, 4) Cut unnecessary subscriptions. Would you like me to explain any of these in detail?'),
        ('user', 'Tell me about the 50/30/20 rule'),
        ('assistant', 'The 50/30/20 rule is a simple budgeting method: 50% of income for needs (rent, food, bills), 30% for wants (entertainment, dining out), and 20% for savings and debt repayment. Based on your ₹30,000 salary, that would be ₹15,000 for needs, ₹9,000 for wants, and ₹6,000 for savings!'),
    ]
    
    for role, content in chat_messages:
        cursor.execute('''
            INSERT INTO chat_messages (user_id, role, content)
            VALUES (?, ?, ?)
        ''', (user_id, role, content))
    
    print(f"✅ Added {len(chat_messages)} chat messages")
    
    conn.commit()
    conn.close()
    
    print("\n" + "="*50)
    print("✨ Database seeded successfully!")
    print("="*50)
    print("\n📝 Demo Account Credentials:")
    print("   Email: demo@moneymate.com")
    print("   Password: demo123")
    print("\n🚀 You can now login and explore the app!")
    print("="*50)

if __name__ == '__main__':
    seed_database()
