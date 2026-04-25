from models.database import get_connection
from models.user import User

class UserService:
    @staticmethod
    def add_user(user_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO users (username, role)
        VALUES (?, ?)
        ''', (user_data['username'], user_data['role']))
        
        user_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return user_id
    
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
