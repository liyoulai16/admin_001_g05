import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os

class ProductInventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("商店商品台账工具")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # 设置主题样式
        self.style = ttk.Style()
        self.style.theme_use("clam")
        
        # 配置样式
        # 主窗口背景色
        self.root.configure(bg="#f0f0f0")
        
        # 按钮样式
        self.style.configure("TButton", font=("Microsoft YaHei", 10), padding=6, background="#4CAF50", foreground="white")
        self.style.map("TButton", background=[("active", "#45a049")])
        
        # 标签样式
        self.style.configure("TLabel", font=("Microsoft YaHei", 10), background="#f0f0f0")
        
        # 输入框样式
        self.style.configure("TEntry", font=("Microsoft YaHei", 10), padding=4, fieldbackground="white")
        
        # 树视图样式
        self.style.configure("Treeview", font=("Microsoft YaHei", 9), background="white", fieldbackground="white")
        self.style.configure("Treeview.Heading", font=("Microsoft YaHei", 10, "bold"), background="#4CAF50", foreground="white")
        self.style.map("Treeview.Heading", background=[("active", "#45a049")])
        
        # 标签框样式
        self.style.configure("TLabelframe", font=("Microsoft YaHei", 10, "bold"), background="#f0f0f0")
        self.style.configure("TLabelframe.Label", font=("Microsoft YaHei", 10, "bold"), background="#f0f0f0")
        
        # 标签页样式
        self.style.configure("TNotebook", background="#f0f0f0")
        self.style.configure("TNotebook.Tab", font=("Microsoft YaHei", 10), padding=[10, 5], background="#e0e0e0")
        self.style.map("TNotebook.Tab", background=[("selected", "#4CAF50"), ("active", "#a5d6a7")], foreground=[("selected", "white")])
        
        # 框架样式
        self.style.configure("TFrame", background="#f0f0f0")
        
        # 初始化数据库
        self.db_path = os.path.join(os.path.dirname(__file__), "inventory.db")
        self.init_db()
        
        # 创建主框架
        self.main_frame = ttk.Frame(self.root, padding=10)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标签页
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 商品分类管理标签页
        self.category_frame = ttk.Frame(self.notebook, padding=10)
        self.category_frame.configure(style="TFrame")
        self.notebook.add(self.category_frame, text="商品分类管理")
        
        # 商品档案管理标签页
        self.product_frame = ttk.Frame(self.notebook, padding=10)
        self.product_frame.configure(style="TFrame")
        self.notebook.add(self.product_frame, text="商品档案管理")
        
        # 初始化标签页内容
        self.init_category_tab()
        self.init_product_tab()
    
    def init_db(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建商品分类表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            description TEXT
        )
        ''')
        
        # 创建商品表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category_id INTEGER,
            price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            description TEXT,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        )
        ''')
        
        # 插入默认分类
        try:
            cursor.execute("INSERT INTO categories (name, description) VALUES (?, ?)", 
                          ("未分类", "默认分类"))
            conn.commit()
        except sqlite3.IntegrityError:
            pass  # 分类已存在
        
        conn.close()
    
    def init_category_tab(self):
        """初始化商品分类管理标签页"""
        # 创建添加分类区域
        add_frame = ttk.LabelFrame(self.category_frame, text="添加分类", padding=10)
        add_frame.pack(fill=tk.X, pady=5)
        
        # 分类名称
        ttk.Label(add_frame, text="分类名称:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.category_name_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.category_name_var, width=30).grid(row=0, column=1, padx=5, pady=5)
        
        # 分类描述
        ttk.Label(add_frame, text="分类描述:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.category_desc_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.category_desc_var, width=50).grid(row=1, column=1, padx=5, pady=5)
        
        # 添加按钮
        ttk.Button(add_frame, text="添加分类", command=self.add_category).grid(row=2, column=1, padx=5, pady=10, sticky=tk.E)
        
        # 创建分类列表区域
        list_frame = ttk.LabelFrame(self.category_frame, text="分类列表", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 分类树视图
        self.category_tree = ttk.Treeview(list_frame, columns=("id", "name", "description"), show="headings")
        self.category_tree.heading("id", text="ID")
        self.category_tree.heading("name", text="分类名称")
        self.category_tree.heading("description", text="分类描述")
        
        # 设置列宽
        self.category_tree.column("id", width=50, anchor=tk.CENTER)
        self.category_tree.column("name", width=150, anchor=tk.W)
        self.category_tree.column("description", width=400, anchor=tk.W)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.category_tree.yview)
        self.category_tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.category_tree.pack(fill=tk.BOTH, expand=True)
        
        # 绑定双击事件
        self.category_tree.bind("<Double-1>", self.edit_category)
        
        # 创建操作按钮
        button_frame = ttk.Frame(self.category_frame)
        button_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(button_frame, text="刷新列表", command=self.refresh_category_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="删除选中分类", command=self.delete_category).pack(side=tk.RIGHT, padx=5)
        
        # 刷新分类列表
        self.refresh_category_list()
    
    def init_product_tab(self):
        """初始化商品档案管理标签页"""
        # 创建添加商品区域
        add_frame = ttk.LabelFrame(self.product_frame, text="添加商品", padding=10)
        add_frame.pack(fill=tk.X, pady=5)
        
        # 商品名称
        ttk.Label(add_frame, text="商品名称:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.product_name_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.product_name_var, width=30).grid(row=0, column=1, padx=5, pady=5)
        
        # 商品分类
        ttk.Label(add_frame, text="商品分类:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
        self.product_category_var = tk.StringVar()
        self.category_combobox = ttk.Combobox(add_frame, textvariable=self.product_category_var, width=20)
        self.category_combobox.grid(row=0, column=3, padx=5, pady=5)
        
        # 商品价格
        ttk.Label(add_frame, text="商品价格:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.product_price_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.product_price_var, width=15).grid(row=1, column=1, padx=5, pady=5)
        
        # 商品库存
        ttk.Label(add_frame, text="商品库存:").grid(row=1, column=2, padx=5, pady=5, sticky=tk.W)
        self.product_stock_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.product_stock_var, width=15).grid(row=1, column=3, padx=5, pady=5)
        
        # 商品描述
        ttk.Label(add_frame, text="商品描述:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
        self.product_desc_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.product_desc_var, width=60).grid(row=2, column=1, columnspan=3, padx=5, pady=5)
        
        # 添加按钮
        ttk.Button(add_frame, text="添加商品", command=self.add_product).grid(row=3, column=3, padx=5, pady=10, sticky=tk.E)
        
        # 创建商品列表区域
        list_frame = ttk.LabelFrame(self.product_frame, text="商品列表", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 商品树视图
        self.product_tree = ttk.Treeview(list_frame, columns=("id", "name", "category", "price", "stock", "description"), show="headings")
        self.product_tree.heading("id", text="ID")
        self.product_tree.heading("name", text="商品名称")
        self.product_tree.heading("category", text="商品分类")
        self.product_tree.heading("price", text="商品价格")
        self.product_tree.heading("stock", text="商品库存")
        self.product_tree.heading("description", text="商品描述")
        
        # 设置列宽
        self.product_tree.column("id", width=50, anchor=tk.CENTER)
        self.product_tree.column("name", width=150, anchor=tk.W)
        self.product_tree.column("category", width=100, anchor=tk.W)
        self.product_tree.column("price", width=80, anchor=tk.CENTER)
        self.product_tree.column("stock", width=80, anchor=tk.CENTER)
        self.product_tree.column("description", width=300, anchor=tk.W)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.product_tree.yview)
        self.product_tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.product_tree.pack(fill=tk.BOTH, expand=True)
        
        # 绑定双击事件
        self.product_tree.bind("<Double-1>", self.edit_product)
        
        # 创建操作按钮
        button_frame = ttk.Frame(self.product_frame)
        button_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(button_frame, text="刷新列表", command=self.refresh_product_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="删除选中商品", command=self.delete_product).pack(side=tk.RIGHT, padx=5)
        
        # 刷新分类下拉框和商品列表
        self.refresh_category_combobox()
        self.refresh_product_list()
    
    def add_category(self):
        """添加商品分类"""
        name = self.category_name_var.get().strip()
        description = self.category_desc_var.get().strip()
        
        if not name:
            messagebox.showerror("错误", "分类名称不能为空")
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO categories (name, description) VALUES (?, ?)", (name, description))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("成功", "分类添加成功")
            self.category_name_var.set("")
            self.category_desc_var.set("")
            self.refresh_category_list()
            self.refresh_category_combobox()
        except sqlite3.IntegrityError:
            messagebox.showerror("错误", "分类名称已存在")
        except Exception as e:
            messagebox.showerror("错误", f"添加分类失败: {str(e)}")
    
    def edit_category(self, event):
        """编辑商品分类"""
        selected_item = self.category_tree.selection()
        if not selected_item:
            return
        
        item = self.category_tree.item(selected_item[0])
        category_id = item["values"][0]
        category_name = item["values"][1]
        category_desc = item["values"][2]
        
        # 创建编辑窗口
        edit_window = tk.Toplevel(self.root)
        edit_window.title("编辑分类")
        edit_window.geometry("400x200")
        edit_window.resizable(False, False)
        
        # 分类名称
        ttk.Label(edit_window, text="分类名称:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        name_var = tk.StringVar(value=category_name)
        ttk.Entry(edit_window, textvariable=name_var, width=30).grid(row=0, column=1, padx=10, pady=10)
        
        # 分类描述
        ttk.Label(edit_window, text="分类描述:").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        desc_var = tk.StringVar(value=category_desc)
        ttk.Entry(edit_window, textvariable=desc_var, width=30).grid(row=1, column=1, padx=10, pady=10)
        
        def save_changes():
            new_name = name_var.get().strip()
            new_desc = desc_var.get().strip()
            
            if not new_name:
                messagebox.showerror("错误", "分类名称不能为空")
                return
            
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("UPDATE categories SET name=?, description=? WHERE id=?", 
                              (new_name, new_desc, category_id))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("成功", "分类更新成功")
                edit_window.destroy()
                self.refresh_category_list()
                self.refresh_category_combobox()
            except sqlite3.IntegrityError:
                messagebox.showerror("错误", "分类名称已存在")
            except Exception as e:
                messagebox.showerror("错误", f"更新分类失败: {str(e)}")
        
        # 保存按钮
        ttk.Button(edit_window, text="保存", command=save_changes).grid(row=2, column=1, padx=10, pady=20, sticky=tk.E)
    
    def delete_category(self):
        """删除商品分类"""
        selected_item = self.category_tree.selection()
        if not selected_item:
            messagebox.showwarning("警告", "请先选择要删除的分类")
            return
        
        item = self.category_tree.item(selected_item[0])
        category_id = item["values"][0]
        category_name = item["values"][1]
        
        if category_name == "未分类":
            messagebox.showerror("错误", "默认分类不能删除")
            return
        
        if messagebox.askyesno("确认", f"确定要删除分类 '{category_name}' 吗？"):
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                # 将该分类下的商品移到未分类
                cursor.execute("UPDATE products SET category_id=1 WHERE category_id=?", (category_id,))
                
                # 删除分类
                cursor.execute("DELETE FROM categories WHERE id=?", (category_id,))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("成功", "分类删除成功")
                self.refresh_category_list()
                self.refresh_category_combobox()
                self.refresh_product_list()
            except Exception as e:
                messagebox.showerror("错误", f"删除分类失败: {str(e)}")
    
    def refresh_category_list(self):
        """刷新分类列表"""
        # 清空树视图
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)
        
        # 从数据库获取分类
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM categories")
        categories = cursor.fetchall()
        conn.close()
        
        # 添加到树视图
        for category in categories:
            self.category_tree.insert("", tk.END, values=category)
    
    def refresh_category_combobox(self):
        """刷新分类下拉框"""
        # 从数据库获取分类
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM categories")
        categories = cursor.fetchall()
        conn.close()
        
        # 更新下拉框选项
        category_names = [cat[1] for cat in categories]
        self.category_combobox['values'] = category_names
        if category_names:
            self.category_combobox.current(0)
    
    def add_product(self):
        """添加商品"""
        name = self.product_name_var.get().strip()
        category_name = self.product_category_var.get()
        price = self.product_price_var.get().strip()
        stock = self.product_stock_var.get().strip()
        description = self.product_desc_var.get().strip()
        
        if not name:
            messagebox.showerror("错误", "商品名称不能为空")
            return
        
        if not price:
            messagebox.showerror("错误", "商品价格不能为空")
            return
        
        if not stock:
            messagebox.showerror("错误", "商品库存不能为空")
            return
        
        try:
            price = float(price)
            stock = int(stock)
        except ValueError:
            messagebox.showerror("错误", "价格和库存必须是数字")
            return
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 获取分类ID
            cursor.execute("SELECT id FROM categories WHERE name=?", (category_name,))
            category_id = cursor.fetchone()[0]
            
            # 插入商品
            cursor.execute("INSERT INTO products (name, category_id, price, stock, description) VALUES (?, ?, ?, ?, ?)", 
                          (name, category_id, price, stock, description))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("成功", "商品添加成功")
            self.product_name_var.set("")
            self.product_price_var.set("")
            self.product_stock_var.set("")
            self.product_desc_var.set("")
            self.refresh_product_list()
        except Exception as e:
            messagebox.showerror("错误", f"添加商品失败: {str(e)}")
    
    def edit_product(self, event):
        """编辑商品"""
        selected_item = self.product_tree.selection()
        if not selected_item:
            return
        
        item = self.product_tree.item(selected_item[0])
        product_id = item["values"][0]
        product_name = item["values"][1]
        product_category = item["values"][2]
        product_price = item["values"][3]
        product_stock = item["values"][4]
        product_desc = item["values"][5]
        
        # 创建编辑窗口
        edit_window = tk.Toplevel(self.root)
        edit_window.title("编辑商品")
        edit_window.geometry("500x250")
        edit_window.resizable(False, False)
        
        # 商品名称
        ttk.Label(edit_window, text="商品名称:").grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        name_var = tk.StringVar(value=product_name)
        ttk.Entry(edit_window, textvariable=name_var, width=30).grid(row=0, column=1, padx=10, pady=10)
        
        # 商品分类
        ttk.Label(edit_window, text="商品分类:").grid(row=0, column=2, padx=10, pady=10, sticky=tk.W)
        category_var = tk.StringVar(value=product_category)
        category_combobox = ttk.Combobox(edit_window, textvariable=category_var, width=20)
        
        # 填充分类选项
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM categories")
        categories = [cat[0] for cat in cursor.fetchall()]
        conn.close()
        category_combobox['values'] = categories
        category_combobox.current(categories.index(product_category))
        category_combobox.grid(row=0, column=3, padx=10, pady=10)
        
        # 商品价格
        ttk.Label(edit_window, text="商品价格:").grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        price_var = tk.StringVar(value=str(product_price))
        ttk.Entry(edit_window, textvariable=price_var, width=15).grid(row=1, column=1, padx=10, pady=10)
        
        # 商品库存
        ttk.Label(edit_window, text="商品库存:").grid(row=1, column=2, padx=10, pady=10, sticky=tk.W)
        stock_var = tk.StringVar(value=str(product_stock))
        ttk.Entry(edit_window, textvariable=stock_var, width=15).grid(row=1, column=3, padx=10, pady=10)
        
        # 商品描述
        ttk.Label(edit_window, text="商品描述:").grid(row=2, column=0, padx=10, pady=10, sticky=tk.W)
        desc_var = tk.StringVar(value=product_desc)
        ttk.Entry(edit_window, textvariable=desc_var, width=50).grid(row=2, column=1, columnspan=3, padx=10, pady=10)
        
        def save_changes():
            new_name = name_var.get().strip()
            new_category = category_var.get()
            new_price = price_var.get().strip()
            new_stock = stock_var.get().strip()
            new_desc = desc_var.get().strip()
            
            if not new_name:
                messagebox.showerror("错误", "商品名称不能为空")
                return
            
            if not new_price:
                messagebox.showerror("错误", "商品价格不能为空")
                return
            
            if not new_stock:
                messagebox.showerror("错误", "商品库存不能为空")
                return
            
            try:
                new_price = float(new_price)
                new_stock = int(new_stock)
            except ValueError:
                messagebox.showerror("错误", "价格和库存必须是数字")
                return
            
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                
                # 获取分类ID
                cursor.execute("SELECT id FROM categories WHERE name=?", (new_category,))
                category_id = cursor.fetchone()[0]
                
                # 更新商品
                cursor.execute("UPDATE products SET name=?, category_id=?, price=?, stock=?, description=? WHERE id=?", 
                              (new_name, category_id, new_price, new_stock, new_desc, product_id))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("成功", "商品更新成功")
                edit_window.destroy()
                self.refresh_product_list()
            except Exception as e:
                messagebox.showerror("错误", f"更新商品失败: {str(e)}")
        
        # 保存按钮
        ttk.Button(edit_window, text="保存", command=save_changes).grid(row=3, column=3, padx=10, pady=20, sticky=tk.E)
    
    def delete_product(self):
        """删除商品"""
        selected_item = self.product_tree.selection()
        if not selected_item:
            messagebox.showwarning("警告", "请先选择要删除的商品")
            return
        
        item = self.product_tree.item(selected_item[0])
        product_id = item["values"][0]
        product_name = item["values"][1]
        
        if messagebox.askyesno("确认", f"确定要删除商品 '{product_name}' 吗？"):
            try:
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("成功", "商品删除成功")
                self.refresh_product_list()
            except Exception as e:
                messagebox.showerror("错误", f"删除商品失败: {str(e)}")
    
    def refresh_product_list(self):
        """刷新商品列表"""
        # 清空树视图
        for item in self.product_tree.get_children():
            self.product_tree.delete(item)
        
        # 从数据库获取商品
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
        SELECT p.id, p.name, c.name, p.price, p.stock, p.description 
        FROM products p 
        LEFT JOIN categories c ON p.category_id = c.id
        ''')
        products = cursor.fetchall()
        conn.close()
        
        # 添加到树视图
        for product in products:
            self.product_tree.insert("", tk.END, values=product)

if __name__ == "__main__":
    root = tk.Tk()
    app = ProductInventoryApp(root)
    root.mainloop()