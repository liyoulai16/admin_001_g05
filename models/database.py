import sqlite3
import hashlib

DB_NAME = 'inventory.db'

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 创建分类表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 创建位置分类表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS locations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 创建物品表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category_id INTEGER,
        location_id INTEGER,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (category_id) REFERENCES categories (id),
        FOREIGN KEY (location_id) REFERENCES locations (id)
    )
    ''')
    
    # 创建用户表（添加密码字段）
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # 创建入库记录表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS stock_in_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        previous_quantity INTEGER NOT NULL,
        new_quantity INTEGER NOT NULL,
        operator_id INTEGER,
        operator_name TEXT,
        remark TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (item_id) REFERENCES items (id),
        FOREIGN KEY (operator_id) REFERENCES users (id)
    )
    ''')
    
    # 检查是否已有分类数据，如果没有则添加默认分类
    cursor.execute('SELECT COUNT(*) FROM categories')
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO categories (name, description) VALUES (?, ?)', 
                       ('未分类', '默认分类'))
        cursor.execute('INSERT INTO categories (name, description) VALUES (?, ?)', 
                       ('电子产品', '电子设备及配件'))
        cursor.execute('INSERT INTO categories (name, description) VALUES (?, ?)', 
                       ('办公用品', '办公文具和设备'))
        cursor.execute('INSERT INTO categories (name, description) VALUES (?, ?)', 
                       ('生活用品', '日常使用物品'))
    
    # 检查是否已有位置数据，如果没有则添加默认位置
    cursor.execute('SELECT COUNT(*) FROM locations')
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO locations (name, description) VALUES (?, ?)', 
                       ('未指定', '默认位置'))
        cursor.execute('INSERT INTO locations (name, description) VALUES (?, ?)', 
                       ('仓库A', '主仓库区域A'))
        cursor.execute('INSERT INTO locations (name, description) VALUES (?, ?)', 
                       ('仓库B', '主仓库区域B'))
        cursor.execute('INSERT INTO locations (name, description) VALUES (?, ?)', 
                       ('办公室', '办公区域'))
        cursor.execute('INSERT INTO locations (name, description) VALUES (?, ?)', 
                       ('展厅', '展示区域'))
    
    # 检查是否已有管理员用户，如果没有则创建默认管理员
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] == 0:
        # 创建默认管理员 (admin/admin123) 和普通用户 (user/user123)
        admin_password = hash_password('admin123')
        user_password = hash_password('user123')
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', 
                       ('admin', admin_password, 'admin'))
        cursor.execute('INSERT INTO users (username, password, role) VALUES (?, ?, ?)', 
                       ('user', user_password, 'user'))
    
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_NAME)
