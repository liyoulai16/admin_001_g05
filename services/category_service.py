from models.database import get_connection
from models.category import Category

class CategoryService:
    @staticmethod
    def add_category(category_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO categories (name, description)
        VALUES (?, ?)
        ''', (category_data['name'], category_data.get('description')))
        
        category_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return category_id
    
    @staticmethod
    def get_all_categories():
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM categories ORDER BY name')
        categories = cursor.fetchall()
        
        conn.close()
        
        return [Category(*category) for category in categories]
    
    @staticmethod
    def get_category_by_id(category_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM categories WHERE id = ?', (category_id,))
        category = cursor.fetchone()
        
        conn.close()
        
        return Category(*category) if category else None
    
    @staticmethod
    def get_category_by_name(name):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM categories WHERE name = ?', (name,))
        category = cursor.fetchone()
        
        conn.close()
        
        return Category(*category) if category else None
    
    @staticmethod
    def update_category(category_id, category_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        UPDATE categories SET name = ?, description = ?
        WHERE id = ?
        ''', (category_data['name'], category_data.get('description'), category_id))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    @staticmethod
    def delete_category(category_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        # 检查是否有物品使用此分类
        cursor.execute('SELECT COUNT(*) FROM items WHERE category_id = ?', (category_id,))
        count = cursor.fetchone()[0]
        
        if count > 0:
            conn.close()
            return False
        
        cursor.execute('DELETE FROM categories WHERE id = ?', (category_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
