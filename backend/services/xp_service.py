from database import get_db

def add_xp(user_id, xp_amount):
    conn = get_db()
    cursor = conn.cursor()
    
    user = cursor.execute('SELECT xp FROM users WHERE id = ?', (user_id,)).fetchone()
    new_xp = user['xp'] + xp_amount
    
    cursor.execute('UPDATE users SET xp = ? WHERE id = ?', (new_xp, user_id))
    conn.commit()
    conn.close()
    
    return new_xp

def award_badge(user_id, badge_key):
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO badges (user_id, badge_key) VALUES (?, ?)',
            (user_id, badge_key)
        )
        conn.commit()
        conn.close()
        return True
    except:
        conn.close()
        return False
