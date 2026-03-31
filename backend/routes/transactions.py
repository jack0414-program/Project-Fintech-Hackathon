from flask import Blueprint, request, jsonify
from database import get_db
from middleware.auth import token_required
from services.xp_service import add_xp
from datetime import datetime

transactions_bp = Blueprint('transactions', __name__)

@transactions_bp.route('', methods=['GET'])
@token_required
def get_transactions():
    conn = get_db()
    cursor = conn.cursor()
    
    month = request.args.get('month')
    category = request.args.get('category')
    tx_type = request.args.get('type')
    limit = request.args.get('limit', 50, type=int)
    
    query = 'SELECT * FROM transactions WHERE user_id = ?'
    params = [request.user['id']]
    
    if month:
        query += " AND strftime('%Y-%m', date) = ?"
        params.append(month)
    if category:
        query += ' AND category = ?'
        params.append(category)
    if tx_type:
        query += ' AND type = ?'
        params.append(tx_type)
    
    query += ' ORDER BY date DESC LIMIT ?'
    params.append(limit)
    
    transactions = cursor.execute(query, params).fetchall()
    
    # Get totals for current month
    now = datetime.now().strftime('%Y-%m')
    totals = cursor.execute('''
        SELECT
            SUM(CASE WHEN type='income' THEN amount ELSE 0 END) AS total_income,
            SUM(CASE WHEN type='expense' THEN amount ELSE 0 END) AS total_expense
        FROM transactions
        WHERE user_id = ? AND strftime('%Y-%m', date) = ?
    ''', (request.user['id'], now)).fetchone()
    
    conn.close()
    
    return jsonify({
        'transactions': [dict(tx) for tx in transactions],
        'total_income': totals['total_income'] or 0,
        'total_expense': totals['total_expense'] or 0
    })

@transactions_bp.route('', methods=['POST'])
@token_required
def create_transaction():
    data = request.get_json()
    tx_type = data.get('type')
    amount = data.get('amount')
    category = data.get('category')
    note = data.get('note', '')
    date = data.get('date')
    
    if not all([tx_type, amount, category, date]):
        return jsonify({'error': 'type, amount, category, date required'}), 400
    
    if tx_type not in ['income', 'expense']:
        return jsonify({'error': 'type must be income or expense'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO transactions (user_id, type, amount, category, note, date) VALUES (?, ?, ?, ?, ?, ?)',
        (request.user['id'], tx_type, amount, category, note, date)
    )
    tx_id = cursor.lastrowid
    conn.commit()
    
    transaction = cursor.execute('SELECT * FROM transactions WHERE id = ?', (tx_id,)).fetchone()
    conn.close()
    
    new_xp = add_xp(request.user['id'], 10)
    
    return jsonify({
        'transaction': dict(transaction),
        'xp_earned': 10,
        'new_xp': new_xp
    }), 201

@transactions_bp.route('/<int:tx_id>', methods=['DELETE'])
@token_required
def delete_transaction(tx_id):
    conn = get_db()
    cursor = conn.cursor()
    
    tx = cursor.execute(
        'SELECT * FROM transactions WHERE id = ? AND user_id = ?',
        (tx_id, request.user['id'])
    ).fetchone()
    
    if not tx:
        conn.close()
        return jsonify({'error': 'Transaction not found'}), 404
    
    cursor.execute('DELETE FROM transactions WHERE id = ?', (tx_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Deleted'})
