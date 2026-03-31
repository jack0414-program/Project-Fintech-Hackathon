from flask import Blueprint, request, jsonify
from database import get_db
from middleware.auth import token_required

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('', methods=['GET'])
@token_required
def get_profile():
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT * FROM users WHERE id = ?', (request.user['id'],)).fetchone()
    badges = cursor.execute('SELECT * FROM badges WHERE user_id = ?', (request.user['id'],)).fetchall()
    
    conn.close()
    
    return jsonify({
        'id': user['id'],
        'name': user['name'],
        'email': user['email'],
        'xp': user['xp'],
        'streak': user['streak'],
        'avatar_color': user['avatar_color'],
        'income_range': user['income_range'],
        'primary_goal': user['primary_goal'],
        'money_habit': user['money_habit'],
        'badges': [dict(b) for b in badges]
    })

@profile_bp.route('', methods=['PATCH'])
@token_required
def update_profile():
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT * FROM users WHERE id = ?', (request.user['id'],)).fetchone()
    
    name = data.get('name', user['name'])
    avatar_color = data.get('avatar_color', user['avatar_color'])
    income_range = data.get('income_range', user['income_range'])
    primary_goal = data.get('primary_goal', user['primary_goal'])
    money_habit = data.get('money_habit', user['money_habit'])
    
    cursor.execute('''
        UPDATE users 
        SET name = ?, avatar_color = ?, income_range = ?, primary_goal = ?, money_habit = ?
        WHERE id = ?
    ''', (name, avatar_color, income_range, primary_goal, money_habit, request.user['id']))
    conn.commit()
    
    updated_user = cursor.execute('SELECT * FROM users WHERE id = ?', (request.user['id'],)).fetchone()
    conn.close()
    
    return jsonify({
        'id': updated_user['id'],
        'name': updated_user['name'],
        'email': updated_user['email'],
        'xp': updated_user['xp'],
        'streak': updated_user['streak'],
        'avatar_color': updated_user['avatar_color'],
        'income_range': updated_user['income_range'],
        'primary_goal': updated_user['primary_goal'],
        'money_habit': updated_user['money_habit']
    })
