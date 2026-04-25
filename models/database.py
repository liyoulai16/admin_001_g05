import sqlite3

DB_NAME = 'inventory.db'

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
    
    # 创建物品表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category_id INTEGER,
        quantity INTEGER NOT NULL,
        price REAL NOT NULL,
        location TEXT NOT NULL,
        FOREIGN KEY (category_id) REFERENCES categories (id)
    )
    ''')
    
    # 创建用户表
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        role TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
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
    
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_NAME)
