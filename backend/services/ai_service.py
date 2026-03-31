from config import Config
from database import get_db

def get_ai_response(user_id, message):
    """
    Get AI response using Anthropic Claude API
    For now, returns a placeholder. Add your Anthropic API integration here.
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
    
    conn.close()
    
    # Placeholder response
    # TODO: Integrate with Anthropic Claude API using Config.ANTHROPIC_API_KEY
    response = f"Hi {user['name']}! I'm your MoneyMate AI assistant. I can help you with budgeting, savings goals, and financial advice. What would you like to know?"
    
    return response
