from flask import Blueprint, request, jsonify
from database import get_db
from middleware.auth import token_required
from datetime import datetime, timedelta
import statistics

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/predictive', methods=['GET'])
@token_required
def get_predictive_analytics():
    """Get predictive spending insights"""
    
    conn = get_db()
    cursor = conn.cursor()
    
    user_id = request.user['id']
    
    # Get last 3 months of transactions
    three_months_ago = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
    
    transactions = cursor.execute('''
        SELECT * FROM transactions 
        WHERE user_id = ? AND date >= ? AND type = 'expense'
        ORDER BY date DESC
    ''', (user_id, three_months_ago)).fetchall()
    
    if len(transactions) < 5:
        conn.close()
        return jsonify({
            'predicted_spending': 0,
            'message': 'Not enough data for predictions. Add more transactions!'
        })
    
    # Calculate monthly averages
    monthly_totals = {}
    category_totals = {}
    
    for tx in transactions:
        month = tx['date'][:7]  # YYYY-MM
        category = tx['category']
        amount = tx['amount']
        
        monthly_totals[month] = monthly_totals.get(month, 0) + amount
        category_totals[category] = category_totals.get(category, 0) + amount
    
    # Predict next month spending
    if monthly_totals:
        avg_monthly = statistics.mean(monthly_totals.values())
        predicted_spending = int(avg_monthly * 1.05)  # 5% buffer
    else:
        predicted_spending = 0
    
    # Find top spending category
    top_category = max(category_totals.items(), key=lambda x: x[1]) if category_totals else ('other', 0)
    
    # Calculate current month spending
    current_month = datetime.now().strftime('%Y-%m')
    current_spending = monthly_totals.get(current_month, 0)
    
    # Budget warning
    budget_warning = None
    if current_spending > avg_monthly * 0.8:
        budget_warning = f"You've spent ₹{int(current_spending):,} this month. You're on track to exceed your average!"
    
    # Savings opportunity
    savings_opportunity = None
    if top_category[1] > avg_monthly * 0.3:
        potential_savings = int(top_category[1] * 0.2)  # 20% reduction
        savings_opportunity = potential_savings
    
    # Unusual spending detection
    unusual_spending = False
    unusual_category = None
    unusual_percent = 0
    
    if len(monthly_totals) >= 2:
        for category, total in category_totals.items():
            avg_for_category = total / len(monthly_totals)
            current_month_category = sum(tx['amount'] for tx in transactions 
                                        if tx['category'] == category and tx['date'].startswith(current_month))
            
            if current_month_category > avg_for_category * 1.5:
                unusual_spending = True
                unusual_category = category
                unusual_percent = int(((current_month_category / avg_for_category) - 1) * 100)
                break
    
    # Get spending trends
    sorted_months = sorted(monthly_totals.keys())
    trend = 'stable'
    if len(sorted_months) >= 2:
        recent = monthly_totals[sorted_months[-1]]
        previous = monthly_totals[sorted_months[-2]]
        if recent > previous * 1.1:
            trend = 'increasing'
        elif recent < previous * 0.9:
            trend = 'decreasing'
    
    conn.close()
    
    return jsonify({
        'predicted_spending': predicted_spending,
        'current_spending': int(current_spending),
        'average_monthly': int(avg_monthly) if monthly_totals else 0,
        'budget_warning': budget_warning,
        'savings_opportunity': savings_opportunity,
        'top_category': top_category[0],
        'unusual_spending': unusual_spending,
        'unusual_category': unusual_category,
        'unusual_percent': unusual_percent,
        'trend': trend,
        'insights': generate_insights(predicted_spending, current_spending, avg_monthly if monthly_totals else 0, trend)
    })

def generate_insights(predicted, current, average, trend):
    """Generate actionable insights"""
    insights = []
    
    if trend == 'increasing':
        insights.append({
            'type': 'warning',
            'message': 'Your spending is trending upward. Consider reviewing your budget.'
        })
    elif trend == 'decreasing':
        insights.append({
            'type': 'success',
            'message': 'Great job! Your spending is decreasing. Keep it up!'
        })
    
    if current > average * 0.9:
        insights.append({
            'type': 'info',
            'message': f'You\'re likely to spend ₹{predicted:,} this month based on your patterns.'
        })
    
    if current < average * 0.7:
        insights.append({
            'type': 'success',
            'message': 'You\'re spending less than usual this month. Excellent control!'
        })
    
    return insights
