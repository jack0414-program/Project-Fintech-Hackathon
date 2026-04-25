from config import Config
from database import get_db
import random
import re

def extract_numbers(text):
    """Extract numbers from text"""
    numbers = re.findall(r'\d+', text)
    return [int(n) for n in numbers] if numbers else []

def calculate_response(message, user_data):
    """Handle calculation questions"""
    numbers = extract_numbers(message)
    if len(numbers) >= 2:
        if 'emi' in message.lower():
            principal = numbers[0] * 100000 if numbers[0] < 100 else numbers[0]
            rate = numbers[1] if numbers[1] < 20 else 8.5
            years = numbers[2] if len(numbers) > 2 else 20
            
            monthly_rate = rate / (12 * 100)
            months = years * 12
            emi = principal * monthly_rate * ((1 + monthly_rate) ** months) / (((1 + monthly_rate) ** months) - 1)
            total = emi * months
            interest = total - principal
            
            return f"💰 EMI Calculation:\n\nLoan: ₹{principal:,.0f}\nRate: {rate}% per year\nTenure: {years} years\n\n📊 Results:\n• Monthly EMI: ₹{emi:,.0f}\n• Total payment: ₹{total:,.0f}\n• Total interest: ₹{interest:,.0f}\n\n💡 Tip: Prepay to save on interest!"
    
    return None

def get_smart_response(user_id, message):
    """Ultra-intelligent AI response system"""
    
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    recent_transactions = cursor.execute(
        'SELECT * FROM transactions WHERE user_id = ? ORDER BY date DESC LIMIT 10',
        (user_id,)
    ).fetchall()
    goals = cursor.execute('SELECT * FROM goals WHERE user_id = ?', (user_id,)).fetchall()
    
    total_income = cursor.execute(
        'SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE user_id = ? AND type = "income"',
        (user_id,)
    ).fetchone()[0]
    
    total_expense = cursor.execute(
        'SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE user_id = ? AND type = "expense"',
        (user_id,)
    ).fetchone()[0]
    
    conn.close()
    
    message_lower = message.lower()
    balance = total_income - total_expense
    goal_count = len(goals)
    
    # Try calculation first
    calc_response = calculate_response(message, {'balance': balance, 'income': total_income})
    if calc_response:
        return calc_response
    
    # Question patterns
    question_patterns = {
        'how': ['how to', 'how can', 'how do', 'how much', 'how many'],
        'what': ['what is', 'what are', 'what should', 'what about'],
        'why': ['why should', 'why is', 'why do'],
        'when': ['when should', 'when to', 'when is'],
        'where': ['where to', 'where can', 'where should'],
        'which': ['which is', 'which are', 'which should'],
        'should': ['should i', 'should we'],
        'can': ['can i', 'can you'],
        'will': ['will i', 'will it'],
    }
    
    # Detect question type
    question_type = None
    for qtype, patterns in question_patterns.items():
        if any(pattern in message_lower for pattern in patterns):
            question_type = qtype
            break
    
    # Smart contextual responses based on question type
    if question_type == 'how':
        if 'much' in message_lower:
            if 'save' in message_lower:
                savings_rate = min(30, max(10, int(total_income * 0.2) if total_income > 0 else 20))
                return f"💰 How much to save?\n\nBased on your income (₹{total_income:,.0f}), I recommend:\n\n🎯 Minimum: 10-15% (₹{total_income * 0.1:,.0f})\n✅ Good: 20-25% (₹{total_income * 0.2:,.0f})\n🌟 Excellent: 30%+ (₹{total_income * 0.3:,.0f})\n\nStart with what's comfortable and increase gradually. Even ₹1000/month is better than nothing!\n\n💡 Automate it: Set up auto-transfer on salary day."
            
            elif 'invest' in message_lower:
                return f"📈 How much to invest?\n\nRule of thumb: Start with 10-20% of income\n\nYour income: ₹{total_income:,.0f}\nSuggested: ₹{total_income * 0.15:,.0f}/month\n\n🎯 Allocation:\n• 60% Equity (mutual funds/stocks)\n• 30% Debt (FD/bonds)\n• 10% Gold\n\n💡 Start small:\n• ₹500/month in index fund\n• Increase 10% yearly\n• Stay invested 5+ years\n\nTime in market > Timing the market!"
        
        elif 'start' in message_lower:
            return f"🚀 How to start?\n\n1️⃣ Track expenses (you're already doing this!)\n2️⃣ Build emergency fund (₹{total_expense * 6:,.0f})\n3️⃣ Clear high-interest debt\n4️⃣ Start SIP (₹500-1000/month)\n5️⃣ Get term insurance\n6️⃣ Increase income\n7️⃣ Learn continuously\n\n💡 You're on step 1! Keep going!\n\nNext: Set up emergency fund goal in FinBot."
    
    elif question_type == 'what':
        if 'best' in message_lower:
            return "🏆 What's best?\n\nDepends on your:\n• Age & goals\n• Risk appetite\n• Time horizon\n• Current finances\n\n💡 Generally:\n• 20s: Aggressive equity (80%)\n• 30s: Balanced (60% equity)\n• 40s: Conservative (40% equity)\n• 50s+: Safe (20% equity)\n\n🎯 Best universal advice:\n• Emergency fund first\n• Term insurance\n• Index fund SIP\n• PPF for tax saving\n• Health insurance\n\nTell me your age/goal for specific advice!"
        
        elif 'difference' in message_lower:
            return "🔄 Key differences:\n\n📊 SIP vs Lump sum:\n• SIP: Regular small amounts\n• Lump sum: One-time big amount\n• SIP better for beginners\n\n💳 Debit vs Credit:\n• Debit: Your money\n• Credit: Bank's money (pay back)\n• Credit builds credit score\n\n🏦 FD vs MF:\n• FD: Fixed, safe, low returns\n• MF: Variable, risky, high returns\n• FD for short-term, MF for long-term\n\nWhat specific comparison do you need?"
    
    elif question_type == 'should':
        if 'buy' in message_lower:
            return "🤔 Should you buy?\n\nAsk yourself:\n1. Do I NEED it or WANT it?\n2. Can I afford it without debt?\n3. Will I use it regularly?\n4. Is there a cheaper alternative?\n5. Can I wait 24 hours?\n\n💡 The 30-day rule:\n• Want something expensive?\n• Wait 30 days\n• Still want it? Buy it\n• Forgot about it? Saved money!\n\n🎯 For big purchases:\n• Have emergency fund? ✓\n• Paid off high-interest debt? ✓\n• Saved 20% down payment? ✓\n• EMI < 40% income? ✓\n\nAll yes? Go ahead!"
        
        elif 'invest' in message_lower:
            return f"📈 Should you invest?\n\nYES, if you have:\n✅ Emergency fund (3-6 months)\n✅ No high-interest debt\n✅ Stable income\n✅ Long-term horizon (5+ years)\n✅ Basic financial knowledge\n\nYour status:\n• Balance: ₹{balance:,.0f}\n• Goals: {goal_count}\n\n💡 Start with:\n• Index funds (Nifty 50)\n• ₹500-1000/month SIP\n• Increase 10% yearly\n\n⚠️ Don't invest:\n• Emergency fund money\n• Money needed in <3 years\n• Borrowed money\n\nReady to start?"
    
    elif question_type == 'when':
        return "⏰ When to start?\n\nNOW! ⚡\n\nTime is your biggest asset:\n\n📊 Starting at 25 vs 35:\n• ₹5K/month for 30 years at 12%\n• Start at 25: ₹1.76 Crores\n• Start at 35: ₹58 Lakhs\n• Difference: ₹1.18 Crores!\n\n💡 Best times:\n• Emergency fund: TODAY\n• Investing: After emergency fund\n• Insurance: When you have dependents\n• Tax planning: Start of financial year\n• Retirement planning: First job\n\n🎯 Don't wait for:\n• Perfect time (doesn't exist)\n• More money (start small)\n• Market correction (time in > timing)\n\nStart with ₹100 if that's all you have!"
    
    elif question_type == 'why':
        return "🤔 Why is it important?\n\n💰 Financial planning:\n• Freedom to choose\n• Stress-free life\n• Achieve dreams\n• Secure future\n• Help others\n\n📈 Investing:\n• Beat inflation\n• Grow wealth\n• Passive income\n• Early retirement\n• Financial independence\n\n🎯 Tracking expenses:\n• Know where money goes\n• Find leaks\n• Make better decisions\n• Reach goals faster\n\n💡 The real why:\nMoney = Options = Freedom\n\nWhat specific 'why' do you want to know?"
    
    elif question_type == 'where':
        return "📍 Where to invest/save?\n\n🏦 Safe options (Low risk, low return):\n• Savings account (3-4%)\n• FD (5-7%)\n• PPF (7-7.5%)\n• Post office schemes\n\n📊 Moderate (Medium risk, medium return):\n• Debt mutual funds (7-9%)\n• Balanced funds (9-11%)\n• Gold bonds (2.5% + price)\n\n📈 Growth (High risk, high return):\n• Equity mutual funds (12-15%)\n• Index funds (10-12%)\n• Direct stocks (variable)\n\n💡 Diversify:\n• 60% equity\n• 30% debt\n• 10% gold\n\nYour age and goals matter! Tell me more?"
    
    elif question_type == 'which':
        return "🎯 Which one to choose?\n\nDepends on:\n• Your goal\n• Time horizon\n• Risk appetite\n• Current age\n• Financial situation\n\n💡 Quick guide:\n\n🏃 Short-term (<3 years):\n• FD, liquid funds\n• Low risk\n\n🚶 Medium-term (3-5 years):\n• Balanced funds\n• Moderate risk\n\n🏃‍♂️ Long-term (5+ years):\n• Equity funds\n• Higher risk, higher returns\n\n🎯 For specific recommendation:\nTell me:\n1. Your goal\n2. Time horizon\n3. Amount\n\nI'll suggest the best option!"
    
    # Advanced topic detection
    advanced_topics = {
        'inflation': "📈 Inflation explained!\n\nWhat it is:\n• Prices increase over time\n• Money loses value\n• ₹100 today ≠ ₹100 tomorrow\n\n💰 India's inflation: ~6% yearly\n\nImpact:\n• ₹1L today = ₹55K in 10 years\n• Need to earn >6% to grow wealth\n• FD (6%) barely maintains value\n\n🎯 Beat inflation:\n• Equity: 12-15% returns\n• Real estate: 8-10%\n• Gold: 8-9%\n\n💡 Rule: Invest in assets that beat inflation!\n\nYour money should work harder than inflation.",
        
        'compound': "🚀 Compounding = Magic!\n\nEinstein: 'Compound interest is the 8th wonder'\n\n📊 Example:\n₹10,000/month at 12% for:\n• 10 years: ₹23 Lakhs\n• 20 years: ₹1 Crore\n• 30 years: ₹3.5 Crores\n\n💡 The secret:\n• Returns generate returns\n• Time is key\n• Start early = exponential growth\n\n🎯 Maximize compounding:\n• Start NOW\n• Stay invested long-term\n• Reinvest returns\n• Don't withdraw\n• Increase SIP yearly\n\nTime + Patience = Wealth!",
        
        'diversif': "🎯 Diversification = Safety!\n\nDon't put all eggs in one basket!\n\n📊 Ideal portfolio:\n• 60% Equity (growth)\n• 20% Debt (stability)\n• 10% Gold (hedge)\n• 10% Cash (liquidity)\n\n💡 Within equity:\n• 50% Large cap\n• 30% Mid cap\n• 20% Small cap\n\n🎯 Benefits:\n• Reduces risk\n• Smoothens returns\n• Better sleep at night\n• One falls, others rise\n\n⚠️ Over-diversification:\n• Don't buy 20 mutual funds\n• 4-5 funds enough\n• Quality > Quantity\n\nBalance is key!",
        
        'risk': "⚠️ Risk & Return!\n\nHigher return = Higher risk\nAlways!\n\n📊 Risk levels:\n\n🟢 Low risk (3-7%):\n• FD, PPF, bonds\n• Safe but slow\n• For short-term goals\n\n🟡 Medium risk (8-11%):\n• Balanced funds\n• Moderate growth\n• 3-5 year goals\n\n🔴 High risk (12-15%+):\n• Equity, stocks\n• High growth potential\n• 5+ year goals\n• Can lose money short-term\n\n💡 Your risk capacity:\n• Age: Young = more risk\n• Income: Stable = more risk\n• Goals: Long-term = more risk\n• Personality: Comfortable?\n\n🎯 Balance risk & return based on YOUR situation!",
    }
    
    for topic, response in advanced_topics.items():
        if topic in message_lower:
            return response
    
    # Fallback: Intelligent general response
    return f"🤖 I'm FinBot, your financial advisor!\n\nI noticed you asked: \"{message}\"\n\nI can help with:\n💰 Budgeting & saving (₹{balance:,.0f} current balance)\n📈 Investing & wealth building\n🏦 Banking & accounts\n💳 Credit cards & loans\n🎯 Goal planning ({goal_count} active)\n🏠 Real estate & property\n📊 Tax planning & optimization\n🛡️ Insurance guidance\n\n💡 Try asking:\n• \"How much should I save?\"\n• \"Best investment for beginners?\"\n• \"Should I buy a car?\"\n• \"Tax saving options?\"\n• \"Calculate EMI for 50 lakh loan\"\n\nOr just chat naturally - I understand context! 😊"
