from flask import Blueprint, request, jsonify
from database import get_db
from middleware.auth import token_required
from services.xp_service import add_xp

goals_bp = Blueprint('goals', __name__)

@goals_bp.route('', methods=['GET'])
@token_required
def get_goals():
    conn = get_db()
    goals = conn.execute('SELECT * FROM goals WHERE user_id = ? ORDER BY created_at DESC',
                         (request.user['id'],)).fetchall()
    conn.close()
    
    return jsonify({'goals': [dict(g) for g in goals]})

@goals_bp.route('', methods=['POST'])
@token_required
def create_goal():
    data = request.get_json()
    name = data.get('name')
    target_amount = data.get('target_amount')
    emoji = data.get('emoji', '🎯')
    monthly_contribution = data.get('monthly_contribution', 0)
    
    if not name or not target_amount:
        return jsonify({'error': 'name and target_amount required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO goals (user_id, name, emoji, target_amount, monthly_contribution) VALUES (?, ?, ?, ?, ?)',
        (request.user['id'], name, emoji, target_amount, monthly_contribution)
    )
    goal_id = cursor.lastrowid
    conn.commit()
    
    goal = cursor.execute('SELECT * FROM goals WHERE id = ?', (goal_id,)).fetchone()
    conn.close()
    
    new_xp = add_xp(request.user['id'], 20)
    
    return jsonify({'goal': dict(goal), 'xp_earned': 20, 'new_xp': new_xp}), 201

@goals_bp.route('/<int:goal_id>', methods=['PATCH'])
@token_required
def update_goal(goal_id):
    data = request.get_json()
    
    conn = get_db()
    cursor = conn.cursor()
    
    goal = cursor.execute('SELECT * FROM goals WHERE id = ? AND user_id = ?',
                          (goal_id, request.user['id'])).fetchone()
    
    if not goal:
        conn.close()
        return jsonify({'error': 'Goal not found'}), 404
    
    saved_amount = data.get('saved_amount', goal['saved_amount'])
    monthly_contribution = data.get('monthly_contribution', goal['monthly_contribution'])
    
    cursor.execute(
        'UPDATE goals SET saved_amount = ?, monthly_contribution = ? WHERE id = ?',
        (saved_amount, monthly_contribution, goal_id)
    )
    conn.commit()
    
    updated_goal = cursor.execute('SELECT * FROM goals WHERE id = ?', (goal_id,)).fetchone()
    conn.close()
    
    return jsonify({'goal': dict(updated_goal)})

@goals_bp.route('/<int:goal_id>', methods=['DELETE'])
@token_required
def delete_goal(goal_id):
    conn = get_db()
    cursor = conn.cursor()
    
    goal = cursor.execute('SELECT * FROM goals WHERE id = ? AND user_id = ?',
                          (goal_id, request.user['id'])).fetchone()
    
    if not goal:
        conn.close()
        return jsonify({'error': 'Goal not found'}), 404
    
    cursor.execute('DELETE FROM goals WHERE id = ?', (goal_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Deleted'})
