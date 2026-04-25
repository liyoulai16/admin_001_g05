from models.database import get_connection
from models.location import Location

class LocationService:
    @staticmethod
    def add_location(location_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        INSERT INTO locations (name, description)
        VALUES (?, ?)
        ''', (location_data['name'], location_data.get('description')))
        
        location_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return location_id
    
    @staticmethod
    def get_all_locations():
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM locations ORDER BY id')
        locations = cursor.fetchall()
        
        conn.close()
        
        return [Location(*location) for location in locations]
    
    @staticmethod
    def get_location_by_id(location_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM locations WHERE id = ?', (location_id,))
        location = cursor.fetchone()
        
        conn.close()
        
        return Location(*location) if location else None
    
    @staticmethod
    def get_location_by_name(name):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM locations WHERE name = ?', (name,))
        location = cursor.fetchone()
        
        conn.close()
        
        return Location(*location) if location else None
    
    @staticmethod
    def update_location(location_id, location_data):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        UPDATE locations SET name = ?, description = ?
        WHERE id = ?
        ''', (location_data['name'], location_data.get('description'), location_id))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
    
    @staticmethod
    def delete_location(location_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM items WHERE location_id = ?', (location_id,))
        count = cursor.fetchone()[0]
        
        if count > 0:
            conn.close()
            return False
        
        cursor.execute('DELETE FROM locations WHERE id = ?', (location_id,))
        
        affected_rows = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected_rows > 0
