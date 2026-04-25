from config import Config
from database import get_db
import random
import re

def extract_numbers(text):
    """Extract numbers from text"""
    numbers = re.findall(r'\d+', text)
    return [int(n) for n in numbers] if numbers else []

def get_ai_response(user_id, message):
    """
    Get AI response with comprehensive financial advice
    """
    
    # Get user context
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    recent_transactions = cursor.execute(
        'SELECT * FROM transactions WHERE user_id = ? ORDER BY date DESC LIMIT 10',
        (user_id,)
    ).fetchall()
    goals = cursor.execute('SELECT * FROM goals WHERE user_id = ?', (user_id,)).fetchall()
    
    # Calculate financial stats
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
    
    # Enhanced keyword matching with more comprehensive responses
    if any(word in message_lower for word in ['save', 'saving', 'savings']):
        responses = [
            f"Great question about saving! Based on your data, you've earned ₹{total_income:,.0f} and spent ₹{total_expense:,.0f}. Here are my top tips:\n\n1. Follow the 50/30/20 rule: 50% needs, 30% wants, 20% savings\n2. Automate your savings - set up automatic transfers\n3. Start an emergency fund with 3-6 months of expenses\n4. Cut unnecessary subscriptions\n5. Use the 24-hour rule before big purchases",
            f"Smart thinking about savings! Your current balance is ₹{total_income - total_expense:,.0f}. Try these strategies:\n\n• Pay yourself first - save before spending\n• Use high-yield savings accounts\n• Set specific savings goals\n• Track every expense\n• Challenge yourself with no-spend days",
        ]
        return random.choice(responses)
    
    elif any(word in message_lower for word in ['budget', 'budgeting']):
        avg_expense = total_expense / max(len(recent_transactions), 1)
        return f"Let's talk budgeting! Your average transaction is ₹{avg_expense:,.0f}. Here's a simple budget framework:\n\n📊 50% - Essentials (rent, food, bills)\n🎉 30% - Lifestyle (entertainment, dining)\n💰 20% - Financial goals (savings, investments)\n\nStart by tracking all expenses for a month, then adjust these percentages based on your goals. Would you like help setting up specific budget categories?"
    
    elif any(word in message_lower for word in ['invest', 'investment', 'investing']):
        return f"Investing is key to building wealth! Here's a beginner's roadmap:\n\n1. Build emergency fund first (3-6 months expenses)\n2. Clear high-interest debt\n3. Start with index funds or mutual funds\n4. Consider SIP (Systematic Investment Plan)\n5. Diversify across asset classes\n6. Think long-term (5+ years)\n\n⚠️ Remember: Higher returns = higher risk. Start small, learn as you go, and never invest money you can't afford to lose!"
    
    elif any(word in message_lower for word in ['debt', 'loan', 'credit']):
        return "Managing debt wisely is crucial! Here's my advice:\n\n1. List all debts with interest rates\n2. Pay minimums on all, extra on highest rate\n3. Consider debt snowball method\n4. Negotiate lower interest rates\n5. Avoid new debt while paying off existing\n6. Build emergency fund to avoid future debt\n\nCredit cards: Pay full balance monthly to avoid interest. Use them for rewards, not to spend money you don't have!"
    
    elif any(word in message_lower for word in ['goal', 'goals']):
        goal_count = len(goals)
        if goal_count > 0:
            return f"You have {goal_count} active goal(s)! 🎯 Here's how to crush them:\n\n• Break big goals into smaller milestones\n• Set specific deadlines\n• Automate contributions\n• Review progress monthly\n• Celebrate small wins\n• Adjust as needed\n\nRemember: A goal without a plan is just a wish. You're already ahead by tracking your goals in FinBot!"
        else:
            return "Setting financial goals is powerful! 🎯 Try these:\n\n• Emergency fund (3-6 months expenses)\n• Vacation fund\n• Down payment for house/car\n• Retirement savings\n• Education fund\n\nMake goals SMART: Specific, Measurable, Achievable, Relevant, Time-bound. Start with one goal and build from there!"
    
    elif any(word in message_lower for word in ['emergency', 'fund']):
        target_emergency = total_expense * 6
        return f"Emergency funds are financial safety nets! 🆘\n\nBased on your expenses (₹{total_expense:,.0f}), aim for ₹{target_emergency:,.0f} (6 months).\n\nHow to build it:\n1. Start with ₹1,000 goal\n2. Save 10-20% of income monthly\n3. Keep in liquid, accessible account\n4. Don't touch unless true emergency\n5. Rebuild after using it\n\nTrue emergencies: job loss, medical bills, urgent repairs. NOT: sales, vacations, or wants!"
    
    elif any(word in message_lower for word in ['expense', 'spending', 'spend']):
        if total_expense > 0:
            return f"You've spent ₹{total_expense:,.0f} so far. Let's optimize! 💸\n\nQuick wins to reduce expenses:\n• Cook at home (saves 40-50%)\n• Cancel unused subscriptions\n• Use public transport\n• Buy generic brands\n• Wait 24hrs before purchases\n• Use cashback apps\n• Negotiate bills\n\nSmall changes add up! Cutting ₹100/day = ₹36,500/year saved! Track it all in FinBot."
        else:
            return "Smart spending is about value, not just price! 💸\n\nBefore buying, ask:\n1. Do I need this or want this?\n2. Can I afford it?\n3. Is there a cheaper alternative?\n4. Will I use it regularly?\n5. Can I wait 24 hours?\n\nTrack every expense in FinBot to spot patterns and cut waste!"
    
    elif any(word in message_lower for word in ['income', 'earn', 'money']):
        return f"Your total income is ₹{total_income:,.0f}! 💰 Ways to increase it:\n\n• Ask for a raise (prepare your case)\n• Start a side hustle\n• Freelance your skills\n• Sell unused items\n• Passive income (dividends, rent)\n• Upskill for better opportunities\n• Monetize hobbies\n\nRemember: Earning more is great, but managing it well is crucial. Avoid lifestyle inflation!"
    
    elif any(word in message_lower for word in ['tip', 'tips', 'advice', 'help']):
        tips = [
            "💡 Top money tip: Track every rupee! You can't manage what you don't measure. FinBot makes this easy!",
            "💡 Golden rule: Pay yourself first! Save 20% of income before spending on anything else.",
            "💡 Avoid lifestyle inflation! When income increases, increase savings, not spending.",
            "💡 Use the 24-hour rule: Wait a day before any purchase over ₹1,000. Impulse fades!",
            "💡 Automate finances: Set up auto-transfers for savings and bill payments. Set it and forget it!",
            "💡 Review finances monthly: 30 minutes can save thousands. Check spending, adjust budget, track goals.",
        ]
        return random.choice(tips)
    
    elif any(word in message_lower for word in ['hello', 'hi', 'hey']):
        return f"Hey {user['name']}! 👋 I'm your AI financial advisor. I can help with:\n\n• Budgeting strategies\n• Savings tips\n• Investment basics\n• Debt management\n• Goal setting\n• Expense tracking\n\nWhat would you like to know about?"
    
    elif any(word in message_lower for word in ['thank', 'thanks']):
        return "You're welcome! 😊 I'm here anytime you need financial advice. Keep up the great work with your finances!"
    
    else:
        # Smart fallback with context-aware responses
        balance = total_income - total_expense
        goal_count = len(goals)
        
        # Check for specific financial terms and provide relevant advice
        if any(word in message_lower for word in ['tax', 'taxes', '80c', 'deduction']):
            return "Tax planning is crucial! 🧾 Here's what you should know:\n\n💰 Section 80C (₹1.5L limit):\n• PPF, EPF contributions\n• ELSS mutual funds\n• Life insurance premiums\n• NSC, tax-saving FDs\n• Home loan principal\n\n📊 Other deductions:\n• 80D: Health insurance (₹25K-₹100K)\n• 80E: Education loan interest\n• 80G: Donations\n• NPS: Extra ₹50K under 80CCD(1B)\n\nStart tax planning early in the year, not at the last minute!"
        
        elif any(word in message_lower for word in ['mutual fund', 'sip', 'equity', 'stock']):
            return "Investing in markets? Smart move! 📈\n\n🎯 For beginners:\n• Start with index funds (Nifty 50, Sensex)\n• SIP: Invest fixed amount monthly\n• Diversify across large, mid, small cap\n• Long-term horizon (5+ years)\n• Don't panic during market dips\n\n💡 SIP Benefits:\n• Rupee cost averaging\n• Disciplined investing\n• Power of compounding\n• Start with ₹500-1000/month\n\n⚠️ Remember: Past performance ≠ future returns. Invest based on your risk appetite!"
        
        elif any(word in message_lower for word in ['insurance', 'health', 'life', 'term']):
            return "Insurance is financial protection! 🛡️\n\n🏥 Health Insurance:\n• Minimum ₹5L cover per person\n• Family floater for cost savings\n• Check waiting periods\n• Cashless network hospitals\n• Top-up plans for extra coverage\n\n👨‍👩‍👧 Term Life Insurance:\n• Cover = 10-15x annual income\n• Buy young for lower premiums\n• Pure term, avoid ULIPs\n• Online plans are cheaper\n\n💡 Rule: Insurance is for protection, not investment!"
        
        elif any(word in message_lower for word in ['retirement', 'pension', 'nps', 'retire']):
            return "Planning for retirement? Excellent! 👴\n\n🎯 Retirement corpus formula:\n• Need 25-30x annual expenses\n• Start early, retire rich\n• Power of compounding is magical\n\n💰 Retirement instruments:\n• NPS: Tax benefits + market returns\n• PPF: Safe, 7-8% returns\n• EPF: Employer contribution\n• Mutual funds: Higher returns\n• Real estate: Rental income\n\n📊 Example: ₹10K/month SIP for 30 years at 12% = ₹3.5 Crores!\n\nStart NOW, even with small amounts!"
        
        elif any(word in message_lower for word in ['credit card', 'card', 'credit score', 'cibil']):
            return "Credit cards & scores matter! 💳\n\n✅ Credit Card Best Practices:\n• Pay FULL balance every month\n• Use <30% of credit limit\n• Never miss payment dates\n• Avoid cash withdrawals\n• Use for rewards, not loans\n\n📊 Credit Score (CIBIL):\n• 750+: Excellent (best rates)\n• 700-749: Good\n• 650-699: Fair\n• <650: Poor\n\n🎯 Improve score:\n• Pay all bills on time\n• Keep old cards active\n• Don't apply for multiple cards\n• Check report annually (free)\n• Dispute errors immediately\n\nGood credit = Lower interest rates!"
        
        elif any(word in message_lower for word in ['real estate', 'property', 'house', 'home loan']):
            return "Real estate investment? Big decision! 🏠\n\n💰 Home Loan Tips:\n• Down payment: 20-30%\n• EMI < 40% of income\n• Compare interest rates\n• Shorter tenure = less interest\n• Prepay when possible\n\n🎯 Tax benefits:\n• Principal: ₹1.5L (80C)\n• Interest: ₹2L (24b)\n• First-time buyer: Extra ₹1.5L\n\n⚠️ Consider:\n• Location, location, location\n• Resale value\n• Maintenance costs\n• Property taxes\n• Rental yield (if investment)\n\nRent vs Buy? Depends on city, lifestyle, and finances!"
        
        elif any(word in message_lower for word in ['gold', 'silver', 'commodity']):
            return "Investing in gold/commodities? 🪙\n\n✨ Gold investment options:\n• Digital Gold: Start with ₹1\n• Gold ETFs: Stock market\n• Sovereign Gold Bonds: 2.5% interest\n• Physical gold: Jewelry, coins\n\n📊 Allocation:\n• Keep 5-10% portfolio in gold\n• Acts as hedge against inflation\n• Diversification benefit\n\n💡 Best: Sovereign Gold Bonds\n• Govt backed\n• No storage issues\n• Interest income\n• Tax benefits on maturity\n\nGold is insurance, not investment!"
        
        elif any(word in message_lower for word in ['crypto', 'bitcoin', 'cryptocurrency']):
            return "Cryptocurrency? High risk! ⚠️\n\n🎲 Know the risks:\n• Extremely volatile\n• No regulation in India\n• 30% tax + 1% TDS\n• Can lose everything\n• Not backed by govt\n\n💡 If you still want to invest:\n• Only 1-5% of portfolio\n• Money you can afford to lose\n• Research thoroughly\n• Use reputed exchanges\n• Secure your wallet\n\n🎯 Better alternatives:\n• Equity mutual funds\n• Index funds\n• Gold bonds\n\nCrypto is speculation, not investment!"
        
        elif any(word in message_lower for word in ['fd', 'fixed deposit', 'recurring']):
            return "Fixed deposits & RDs? Safe choice! 🏦\n\n💰 Fixed Deposits:\n• Safe, guaranteed returns\n• 5-7% interest (varies)\n• Taxable income\n• Premature withdrawal penalty\n• Senior citizens get 0.5% extra\n\n📊 Recurring Deposits:\n• Monthly savings habit\n• Same as FD returns\n• Flexible amounts\n• Good for short-term goals\n\n⚠️ Limitations:\n• Returns barely beat inflation\n• Tax reduces effective returns\n• Money locked for tenure\n\n💡 Better: Debt mutual funds for >3 years (better tax treatment)"
        
        elif any(word in message_lower for word in ['ppf', 'public provident']):
            return "PPF - Excellent long-term option! 🎯\n\n✅ Benefits:\n• 7-7.5% interest (tax-free)\n• EEE status (exempt-exempt-exempt)\n• Govt backed (100% safe)\n• 15-year lock-in\n• Partial withdrawal after 7 years\n\n💰 Limits:\n• Min: ₹500/year\n• Max: ₹1.5L/year\n• Counts in 80C\n\n🎯 Perfect for:\n• Long-term goals\n• Retirement planning\n• Risk-averse investors\n• Tax saving\n\n💡 Pro tip: Invest before 5th of month to get interest for full month!"
        
        elif any(word in message_lower for word in ['freelance', 'side hustle', 'extra income']):
            return "Side hustle? Great idea! 💼\n\n🚀 Popular options:\n• Freelancing (Upwork, Fiverr)\n• Content creation (YouTube, Blog)\n• Online tutoring\n• Graphic design\n• Web development\n• Social media management\n• Photography\n• Consulting\n\n💡 Getting started:\n• Identify your skills\n• Build portfolio\n• Start with low rates\n• Deliver quality work\n• Get testimonials\n• Scale gradually\n\n💰 Financial tips:\n• Track all income\n• Save 30% for taxes\n• Separate business account\n• Invoice properly\n• Build emergency fund first\n\nYour skills = Your income!"
        
        elif any(word in message_lower for word in ['student', 'college', 'education loan']):
            return "Student finances? Important! 🎓\n\n💰 Money management:\n• Track every expense\n• Use student discounts\n• Cook instead of eating out\n• Share accommodation\n• Use public transport\n• Avoid credit cards initially\n\n📚 Education Loan:\n• Interest deduction (80E)\n• Moratorium period available\n• Compare bank rates\n• Collateral vs non-collateral\n• Start repaying early if possible\n\n🎯 Start investing early:\n• Even ₹500/month helps\n• Learn about money\n• Build credit score\n• Emergency fund crucial\n\nFinancial literacy = Future wealth!"
        
        elif any(word in message_lower for word in ['marriage', 'wedding', 'shaadi']):
            return "Planning a wedding? Budget smart! 💒\n\n💰 Average costs:\n• Small: ₹5-10L\n• Medium: ₹15-25L\n• Large: ₹50L+\n\n🎯 Save money:\n• Off-season dates (30% cheaper)\n• Weekday weddings\n• Limited guest list\n• DIY decorations\n• Digital invites\n• Negotiate with vendors\n• Skip unnecessary rituals\n\n💡 Financial planning:\n• Start saving 2-3 years ahead\n• SIP in mutual funds\n• Avoid loans if possible\n• Prioritize experiences over show-off\n\n⚠️ Don't:\n• Empty savings completely\n• Take high-interest loans\n• Compete with others\n\nMarriage is about love, not loans!"
        
        elif any(word in message_lower for word in ['car', 'vehicle', 'auto loan', 'bike']):
            return "Buying a vehicle? Think carefully! 🚗\n\n💰 True cost of ownership:\n• EMI/Purchase price\n• Insurance (₹15-30K/year)\n• Fuel\n• Maintenance\n• Parking\n• Depreciation (15-20%/year)\n\n🎯 Should you buy?\n• Need vs want?\n• Can you afford 20% down?\n• EMI < 15% of income?\n• Have emergency fund?\n• Considered alternatives?\n\n💡 Smart choices:\n• Buy used (2-3 years old)\n• Fuel-efficient models\n• Low maintenance brands\n• Avoid fancy features\n• Pay cash if possible\n\n⚠️ Car is liability, not asset. Depreciates 50% in 5 years!\n\nUber/Ola might be cheaper!"
        
        elif any(word in message_lower for word in ['travel', 'vacation', 'trip', 'holiday']):
            return "Planning a trip? Budget it! ✈️\n\n💰 Save on travel:\n• Book flights 2-3 months ahead\n• Use incognito mode\n• Flexible dates = cheaper\n• Budget airlines\n• Hostels over hotels\n• Local food over restaurants\n• Public transport\n• Free walking tours\n\n🎯 Travel fund:\n• Set monthly savings goal\n• Use credit card rewards\n• Travel off-season\n• Group trips split costs\n\n💡 Budget breakdown:\n• Flights: 30-40%\n• Stay: 25-30%\n• Food: 20-25%\n• Activities: 15-20%\n• Buffer: 10%\n\n⚠️ Travel insurance is must! Don't skip it.\n\nExperiences > Expenses!"
        
        elif any(word in message_lower for word in ['child', 'kid', 'baby', 'education']):
            return "Planning for children? Start early! 👶\n\n💰 Major expenses:\n• Delivery: ₹50K-3L\n• School: ₹2-5L/year\n• College: ₹10-50L\n• Higher education: ₹20L-1Cr\n\n🎯 Financial planning:\n• Start SIP immediately\n• Sukanya Samriddhi (girl child)\n• PPF for long-term\n• Child insurance plans\n• Education inflation: 10-12%\n\n💡 For ₹50L in 18 years:\n• Need ₹10K/month SIP at 12%\n• Start early = invest less\n\n📚 Education loan backup:\n• Keep as last option\n• Tax benefits available\n• Plan repayment strategy\n\nBest gift = Financial security!"
        
        elif any(word in message_lower for word in ['parents', 'family', 'elderly', 'senior']):
            return "Taking care of parents? Noble! 👨‍👩‍👦\n\n💰 Financial planning:\n• Health insurance (₹10L+)\n• Emergency medical fund\n• Regular income source\n• Pension optimization\n• Senior citizen schemes\n\n🏥 Healthcare:\n• Preventive checkups\n• Medicine costs\n• Home care vs nursing\n• Critical illness cover\n\n💡 Senior citizen benefits:\n• Extra FD interest (0.5%)\n• Tax deduction (₹50K)\n• Senior citizen savings (8%)\n• Reverse mortgage option\n\n🎯 Balance:\n• Your retirement planning\n• Parents' needs\n• Emergency fund\n• Insurance coverage\n\nFamily first, but secure your oxygen mask first!"
        
        # General intelligent response with question type detection
        else:
            # Detect question patterns
            if any(word in message_lower for word in ['how much', 'how many']):
                if 'save' in message_lower:
                    savings_rate = min(30, max(10, int(total_income * 0.2) if total_income > 0 else 20))
                    return f"💰 How much to save?\n\nBased on your income (₹{total_income:,.0f}):\n\n🎯 Minimum: 10-15% (₹{total_income * 0.1:,.0f})\n✅ Good: 20-25% (₹{total_income * 0.2:,.0f})\n🌟 Excellent: 30%+ (₹{total_income * 0.3:,.0f})\n\nStart with what's comfortable and increase gradually!"
                elif 'invest' in message_lower:
                    return f"📈 How much to invest?\n\nRule: 10-20% of income\n\nYour income: ₹{total_income:,.0f}\nSuggested: ₹{total_income * 0.15:,.0f}/month\n\n🎯 Start small (₹500/month) and increase yearly!"
            
            elif any(word in message_lower for word in ['should i', 'should we']):
                return f"🤔 Good question!\n\nTo give you the best advice, I need to know:\n1. Your goal/situation\n2. Time horizon\n3. Current finances\n\nYour stats:\n• Balance: ₹{balance:,.0f}\n• Income: ₹{total_income:,.0f}\n• Goals: {goal_count}\n\nTell me more about what you're considering!"
            
            elif any(word in message_lower for word in ['best', 'better', 'good']):
                return "🏆 What's best depends on YOU!\n\nFactors:\n• Your age & goals\n• Risk appetite\n• Time horizon\n• Current situation\n\n💡 Generally best:\n• Emergency fund (always!)\n• Term insurance\n• Index fund SIP\n• PPF for tax saving\n\nTell me your specific situation for personalized advice!"
            
            elif any(word in message_lower for word in ['calculate', 'calculation', 'emi']):
                return "🧮 I can calculate:\n\n• EMI (loan payments)\n• SIP returns\n• Compound interest\n• Tax savings\n• Retirement corpus\n\n💡 Example questions:\n• \"Calculate EMI for 50 lakh loan at 8% for 20 years\"\n• \"SIP returns for 10000 monthly for 10 years\"\n• \"How much for retirement in 30 years?\"\n\nWhat would you like to calculate?"
            
            elif '?' in message:
                # It's a question but we don't have specific answer
                return f"🤖 Great question!\n\nI'm FinBot, your AI financial advisor. I can help with:\n\n💰 Budgeting & Saving\n📈 Investing & SIP\n🏦 Banking & FD/PPF\n💳 Credit & Loans\n🎯 Goal Planning\n🏠 Real Estate\n📊 Tax Planning\n🛡️ Insurance\n\nYour current stats:\n• Balance: ₹{balance:,.0f}\n• Goals: {goal_count}\n\nCould you rephrase your question or ask about a specific topic? I'm here to help! 😊"
            
            # Default intelligent responses
            responses = [
                f"Hey {user['name']}! 👋 I'm here to help with your finances. Your current balance is ₹{balance:,.0f} with {goal_count} active goals.\n\nI can help you with:\n💰 Budgeting & expense tracking\n📈 Investment advice (SIP, stocks, MF)\n🏦 Savings strategies\n💳 Credit cards & loans\n🎯 Goal planning\n🏠 Real estate & home loans\n📊 Tax planning\n🛡️ Insurance guidance\n\nWhat specific topic would you like to discuss?",
                
                f"Hi {user['name']}! I'm FinBot, your AI financial advisor. 🤖\n\nYour financial snapshot:\n• Total earned: ₹{total_income:,.0f}\n• Total spent: ₹{total_expense:,.0f}\n• Current balance: ₹{balance:,.0f}\n• Active goals: {goal_count}\n\nAsk me anything about:\n• Saving & investing\n• Budgeting tips\n• Debt management\n• Tax planning\n• Insurance\n• Retirement planning\n\nWhat would you like to know?",
                
                f"Hello! 💰 I'm here to help you make smarter financial decisions.\n\nQuick stats:\n• You've saved ₹{balance:,.0f} so far\n• {goal_count} goals in progress\n• {len(recent_transactions)} recent transactions\n\nPopular topics:\n🎯 How to save more money?\n📊 Investment strategies\n💳 Credit card tips\n🏠 Home loan advice\n📈 Mutual funds & SIP\n🛡️ Insurance planning\n\nWhat's on your mind?",
            ]
            return random.choice(responses)

