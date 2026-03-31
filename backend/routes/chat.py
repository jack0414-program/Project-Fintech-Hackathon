from flask import Blueprint, request, jsonify
from database import get_db
from middleware.auth import token_required
from services.ai_service import get_ai_response

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/history', methods=['GET'])
@token_required
def get_chat_history():
    limit = request.args.get('limit', 50, type=int)
    
    conn = get_db()
    messages = conn.execute(
        'SELECT * FROM chat_messages WHERE user_id = ? ORDER BY created_at DESC LIMIT ?',
        (request.user['id'], limit)
    ).fetchall()
    conn.close()
    
    return jsonify({'messages': [dict(m) for m in reversed(messages)]})

@chat_bp.route('/message', methods=['POST'])
@token_required
def send_message():
    data = request.get_json()
    message = data.get('message')
    
    if not message:
        return jsonify({'error': 'message required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Save user message
    cursor.execute(
        'INSERT INTO chat_messages (user_id, role, content) VALUES (?, ?, ?)',
        (request.user['id'], 'user', message)
    )
    conn.commit()
    
    # Get AI response
    ai_response = get_ai_response(request.user['id'], message)
    
    # Save AI response
    cursor.execute(
        'INSERT INTO chat_messages (user_id, role, content) VALUES (?, ?, ?)',
        (request.user['id'], 'assistant', ai_response)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'response': ai_response})
