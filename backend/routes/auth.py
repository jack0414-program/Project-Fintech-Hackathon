from flask import Blueprint, request, jsonify, make_response
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from datetime import datetime, timedelta
from database import get_db
from config import Config
from middleware.auth import token_required

auth_bp = Blueprint('auth', __name__)

def sign_access_token(user):
    payload = {
        'id': user['id'],
        'email': user['email'],
        'name': user['name'],
        'exp': datetime.utcnow() + Config.JWT_ACCESS_TOKEN_EXPIRES
    }
    return jwt.encode(payload, Config.SECRET_KEY, algorithm='HS256')

def sign_refresh_token(user_id):
    payload = {
        'id': user_id,
        'exp': datetime.utcnow() + Config.JWT_REFRESH_TOKEN_EXPIRES
    }
    return jwt.encode(payload, Config.JWT_REFRESH_SECRET, algorithm='HS256')

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    
    if not all([name, email, password]):
        return jsonify({'error': 'All fields are required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if email exists
    existing = cursor.execute('SELECT id FROM users WHERE email = ?', (email,)).fetchone()
    if existing:
        conn.close()
        return jsonify({'error': 'Email already registered'}), 409
    
    # Create user
    password_hash = generate_password_hash(password)
    cursor.execute(
        'INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)',
        (name, email, password_hash)
    )
    user_id = cursor.lastrowid
    conn.commit()
    
    user = {'id': user_id, 'name': name, 'email': email, 'xp': 0, 'streak': 0}
    
    access_token = sign_access_token(user)
    refresh_token = sign_refresh_token(user_id)
    
    # Save refresh token
    expires_at = (datetime.utcnow() + Config.JWT_REFRESH_TOKEN_EXPIRES).isoformat()
    cursor.execute(
        'INSERT INTO refresh_tokens (user_id, token, expires_at) VALUES (?, ?, ?)',
        (user_id, refresh_token, expires_at)
    )
    conn.commit()
    conn.close()
    
    response = make_response(jsonify({'accessToken': access_token, 'user': user}), 201)
    response.set_cookie('refreshToken', refresh_token, httponly=True, max_age=7*24*60*60)
    return response

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    if not user or not check_password_hash(user['password_hash'], password):
        conn.close()
        return jsonify({'error': 'Invalid credentials'}), 401
    
    # Update streak
    today = datetime.now().date().isoformat()
    yesterday = (datetime.now().date() - timedelta(days=1)).isoformat()
    
    if user['last_active'] == yesterday:
        new_streak = user['streak'] + 1
    elif user['last_active'] == today:
        new_streak = user['streak']
    else:
        new_streak = 1
    
    cursor.execute('UPDATE users SET streak = ?, last_active = ? WHERE id = ?',
                   (new_streak, today, user['id']))
    conn.commit()
    
    safe_user = {
        'id': user['id'],
        'name': user['name'],
        'email': user['email'],
        'xp': user['xp'],
        'streak': new_streak,
        'income_range': user['income_range'],
        'primary_goal': user['primary_goal']
    }
    
    access_token = sign_access_token(safe_user)
    refresh_token = sign_refresh_token(user['id'])
    
    expires_at = (datetime.utcnow() + Config.JWT_REFRESH_TOKEN_EXPIRES).isoformat()
    cursor.execute(
        'INSERT INTO refresh_tokens (user_id, token, expires_at) VALUES (?, ?, ?)',
        (user['id'], refresh_token, expires_at)
    )
    conn.commit()
    conn.close()
    
    response = make_response(jsonify({'accessToken': access_token, 'user': safe_user}))
    response.set_cookie('refreshToken', refresh_token, httponly=True, max_age=7*24*60*60)
    return response

@auth_bp.route('/logout', methods=['POST'])
def logout():
    token = request.cookies.get('refreshToken')
    if token:
        conn = get_db()
        conn.execute('DELETE FROM refresh_tokens WHERE token = ?', (token,))
        conn.commit()
        conn.close()
    
    response = make_response(jsonify({'message': 'Logged out successfully'}))
    response.set_cookie('refreshToken', '', expires=0)
    return response

@auth_bp.route('/refresh', methods=['POST'])
def refresh():
    token = request.cookies.get('refreshToken')
    if not token:
        return jsonify({'error': 'No refresh token'}), 401
    
    try:
        payload = jwt.decode(token, Config.JWT_REFRESH_SECRET, algorithms=['HS256'])
    except:
        return jsonify({'error': 'Invalid refresh token'}), 403
    
    conn = get_db()
    cursor = conn.cursor()
    
    token_row = cursor.execute(
        "SELECT * FROM refresh_tokens WHERE token = ? AND expires_at > datetime('now')",
        (token,)
    ).fetchone()
    
    if not token_row:
        conn.close()
        return jsonify({'error': 'Invalid refresh token'}), 403
    
    user = cursor.execute('SELECT * FROM users WHERE id = ?', (payload['id'],)).fetchone()
    conn.close()
    
    if not user:
        return jsonify({'error': 'User not found'}), 403
    
    access_token = sign_access_token(dict(user))
    return jsonify({'accessToken': access_token})

@auth_bp.route('/me', methods=['GET'])
@token_required
def get_me():
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (request.user['id'],)).fetchone()
    conn.close()
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'user': {
            'id': user['id'],
            'name': user['name'],
            'email': user['email'],
            'xp': user['xp'],
            'streak': user['streak'],
            'income_range': user['income_range'],
            'primary_goal': user['primary_goal']
        }
    })
