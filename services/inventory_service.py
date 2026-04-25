from models.database import get_connection
from models.item import Item

class InventoryService:
    @staticmethod
    def add_item(item_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO items (name, category_id, location_id, quantity, price)
        VALUES (?, ?, ?, ?, ?)
        ''', (item_data['name'], item_data.get('category_id'), 
              item_data.get('location_id'), item_data['quantity'], item_data['price']))
        
        item_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return item_id
    
    @staticmethod
    def get_all_items():
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM items')
        items = cursor.fetchall()
        
        conn.close()
        
        return [Item(*item) for item in items]
    
    @staticmethod
    def get_all_items_with_category():
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT i.id, i.name, i.category_id, i.location_id, i.quantity, i.price, 
               c.name as category_name, l.name as location_name
        FROM items i
        LEFT JOIN categories c ON i.category_id = c.id
        LEFT JOIN locations l ON i.location_id = l.id
        ''')
        items = cursor.fetchall()
        
        conn.close()
        
        result = []
        for item in items:
            result.append({
                'id': item[0],
                'name': item[1],
                'category_id': item[2],
                'location_id': item[3],
                'quantity': item[4],
                'price': item[5],
                'category_name': item[6] if item[6] else '未分类',
                'location_name': item[7] if item[7] else '未指定'
            })
        
        return result
    
    @staticmethod
    def get_item_by_id(item_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT i.id, i.name, i.category_id, i.location_id, i.quantity, i.price, 
               c.name as category_name, l.name as location_name
        FROM items i
        LEFT JOIN categories c ON i.category_id = c.id
        LEFT JOIN locations l ON i.location_id = l.id
        WHERE i.id = ?
        ''', (item_id,))
        item = cursor.fetchone()
        
        conn.close()
        
        if item:
            return {
                'id': item[0],
                'name': item[1],
                'category_id': item[2],
                'location_id': item[3],
                'quantity': item[4],
                'price': item[5],
                'category_name': item[6] if item[6] else '未分类',
                'location_name': item[7] if item[7] else '未指定'
            }
        return None
    
    @staticmethod
    def update_item(item_id, item_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        UPDATE items SET name = ?, category_id = ?, location_id = ?, quantity = ?, price = ?
        WHERE id = ?
        ''', (item_data['name'], item_data.get('category_id'), 
              item_data.get('location_id'), item_data['quantity'], 
              item_data['price'], item_id))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    @staticmethod
    def delete_item(item_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM items WHERE id = ?', (item_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
