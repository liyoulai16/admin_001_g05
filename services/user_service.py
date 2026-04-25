from models.database import get_connection, hash_password
from models.user import User

class UserService:
    @staticmethod
    def add_user(user_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        password = user_data.get('password', '')
        if password:
            password = hash_password(password)
        
        cursor.execute('''
        INSERT INTO users (username, password, role)
        VALUES (?, ?, ?)
        ''', (user_data['username'], password, user_data['role']))
        
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return user_id
    
    @staticmethod
    def update_user(user_id, user_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        password = user_data.get('password')
        if password:
            password = hash_password(password)
            cursor.execute('''
            UPDATE users SET username = ?, password = ?, role = ?
            WHERE id = ?
            ''', (user_data['username'], password, user_data['role'], user_id))
        else:
            cursor.execute('''
            UPDATE users SET username = ?, role = ?
            WHERE id = ?
            ''', (user_data['username'], user_data['role'], user_id))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    @staticmethod
    def get_all_users():
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        
        conn.close()
        
        return [User(*user) for user in users]
    
    @staticmethod
    def get_user_by_id(user_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        
        conn.close()
        
        return User(*user) if user else None
    
    @staticmethod
    def get_user_by_username(username):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        
        conn.close()
        
        return User(*user) if user else None
    
    @staticmethod
    def authenticate(username, password):
        user = UserService.get_user_by_username(username)
        if user:
            hashed_password = hash_password(password)
            if user.password == hashed_password:
                return user
        return None
    
    @staticmethod
    def delete_user(user_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
