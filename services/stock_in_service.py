from models.database import get_connection
from models.stock_in_log import StockInLog
from datetime import datetime

class StockInService:
    @staticmethod
    def add_stock_in(item_id, quantity, operator_id=None, operator_name=None, remark=None):
        conn = get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT id, name, quantity FROM items WHERE id = ?', (item_id,))
            item = cursor.fetchone()
            
            if not item:
                conn.close()
                return False, "物品不存在"
            
            item_name = item[1]
            previous_quantity = item[2]
            new_quantity = previous_quantity + quantity
            
            cursor.execute('''
            UPDATE items 
            SET quantity = ?, updated_at = CURRENT_TIMESTAMP 
            WHERE id = ?
            ''', (new_quantity, item_id))
            
            cursor.execute('''
            INSERT INTO stock_in_logs 
            (item_id, quantity, previous_quantity, new_quantity, operator_id, operator_name, remark)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (item_id, quantity, previous_quantity, new_quantity, 
                  operator_id, operator_name, remark))
            
            conn.commit()
            conn.close()
            return True, f"入库成功: {item_name} +{quantity} 件"
            
        except Exception as e:
            conn.rollback()
            conn.close()
            return False, str(e)
    
    @staticmethod
    def get_all_logs(limit=100):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT l.id, l.item_id, l.quantity, l.previous_quantity, l.new_quantity,
               l.operator_id, l.operator_name, l.remark, l.created_at,
               i.name as item_name
        FROM stock_in_logs l
        LEFT JOIN items i ON l.item_id = i.id
        ORDER BY l.created_at DESC
        LIMIT ?
        ''', (limit,))
        
        logs = cursor.fetchall()
        conn.close()
        
        result = []
        for log in logs:
            result.append({
                'id': log[0],
                'item_id': log[1],
                'quantity': log[2],
                'previous_quantity': log[3],
                'new_quantity': log[4],
                'operator_id': log[5],
                'operator_name': log[6],
                'remark': log[7],
                'created_at': log[8],
                'item_name': log[9] if log[9] else '已删除物品'
            })
        
        return result
    
    @staticmethod
    def get_logs_by_item(item_id, limit=50):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT l.id, l.item_id, l.quantity, l.previous_quantity, l.new_quantity,
               l.operator_id, l.operator_name, l.remark, l.created_at,
               i.name as item_name
        FROM stock_in_logs l
        LEFT JOIN items i ON l.item_id = i.id
        WHERE l.item_id = ?
        ORDER BY l.created_at DESC
        LIMIT ?
        ''', (item_id, limit))
        
        logs = cursor.fetchall()
        conn.close()
        
        result = []
        for log in logs:
            result.append({
                'id': log[0],
                'item_id': log[1],
                'quantity': log[2],
                'previous_quantity': log[3],
                'new_quantity': log[4],
                'operator_id': log[5],
                'operator_name': log[6],
                'remark': log[7],
                'created_at': log[8],
                'item_name': log[9] if log[9] else '已删除物品'
            })
        
        return result
    
    @staticmethod
    def get_logs_by_date(start_date, end_date):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT l.id, l.item_id, l.quantity, l.previous_quantity, l.new_quantity,
               l.operator_id, l.operator_name, l.remark, l.created_at,
               i.name as item_name
        FROM stock_in_logs l
        LEFT JOIN items i ON l.item_id = i.id
        WHERE date(l.created_at) BETWEEN ? AND ?
        ORDER BY l.created_at DESC
        ''', (start_date, end_date))
        
        logs = cursor.fetchall()
        conn.close()
        
        result = []
        for log in logs:
            result.append({
                'id': log[0],
                'item_id': log[1],
                'quantity': log[2],
                'previous_quantity': log[3],
                'new_quantity': log[4],
                'operator_id': log[5],
                'operator_name': log[6],
                'remark': log[7],
                'created_at': log[8],
                'item_name': log[9] if log[9] else '已删除物品'
            })
        
        return result
    
    @staticmethod
    def get_log_by_id(log_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
        SELECT l.id, l.item_id, l.quantity, l.previous_quantity, l.new_quantity,
               l.operator_id, l.operator_name, l.remark, l.created_at,
               i.name as item_name, i.quantity as current_quantity
        FROM stock_in_logs l
        LEFT JOIN items i ON l.item_id = i.id
        WHERE l.id = ?
        ''', (log_id,))
        
        log = cursor.fetchone()
        conn.close()
        
        if log:
            return {
                'id': log[0],
                'item_id': log[1],
                'quantity': log[2],
                'previous_quantity': log[3],
                'new_quantity': log[4],
                'operator_id': log[5],
                'operator_name': log[6],
                'remark': log[7],
                'created_at': log[8],
                'item_name': log[9] if log[9] else '已删除物品',
                'current_quantity': log[10]
            }
        return None
    
    @staticmethod
    def delete_log(log_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM stock_in_logs WHERE id = ?', (log_id,))
            log = cursor.fetchone()
            
            if not log:
                conn.close()
                return False, "入库记录不存在"
            
            item_id = log[1]
            quantity = log[2]
            previous_quantity = log[3]
            new_quantity = log[4]
            
            cursor.execute('SELECT id, quantity FROM items WHERE id = ?', (item_id,))
            item = cursor.fetchone()
            
            if item:
                current_quantity = item[1]
                
                if current_quantity < quantity:
                    conn.close()
                    return False, f"无法删除：当前库存 ({current_quantity}) 小于入库数量 ({quantity})，删除后库存将为负数"
                
                updated_quantity = current_quantity - quantity
                cursor.execute('''
                UPDATE items 
                SET quantity = ?, updated_at = CURRENT_TIMESTAMP 
                WHERE id = ?
                ''', (updated_quantity, item_id))
            
            cursor.execute('DELETE FROM stock_in_logs WHERE id = ?', (log_id,))
            
            conn.commit()
            conn.close()
            
            if item:
                return True, f"删除成功：已回滚库存 {quantity} 件"
            else:
                return True, "删除成功（物品已不存在，仅删除记录）"
                
        except Exception as e:
            conn.rollback()
            conn.close()
            return False, str(e)
