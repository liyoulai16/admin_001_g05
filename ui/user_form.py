import tkinter as tk
from tkinter import ttk
from services.user_service import UserService

class UserForm:
    def __init__(self, parent):
        self.parent = parent
        
        self.window = tk.Toplevel(parent)
        self.window.title("用户管理")
        self.window.geometry("500x400")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_form()
    
    def create_form(self):
        form_frame = ttk.Frame(self.window, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # 用户列表
        user_frame = ttk.LabelFrame(form_frame, text="用户列表", padding="10")
        user_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # 创建树状视图
        columns = ("id", "username", "role", "created_at")
        self.tree = ttk.Treeview(user_frame, columns=columns, show="headings")
        
        # 设置列标题
        self.tree.heading("id", text="ID")
        self.tree.heading("username", text="用户名")
        self.tree.heading("role", text="角色")
        self.tree.heading("created_at", text="创建时间")
        
        # 设置列宽
        self.tree.column("id", width=50)
        self.tree.column("username", width=150)
        self.tree.column("role", width=100)
        self.tree.column("created_at", width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # 添加滚动条
        scrollbar = ttk.Scrollbar(self.tree, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 加载数据
        self.load_users()
        
        # 添加用户表单
        add_frame = ttk.LabelFrame(form_frame, text="添加用户", padding="10")
        add_frame.pack(fill=tk.X, pady=10)
        
        # 用户名
        ttk.Label(add_frame, text="用户名:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.username_var = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.username_var, width=30).grid(row=0, column=1, pady=5)
        
        # 角色
        ttk.Label(add_frame, text="角色:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.role_var = tk.StringVar()
        ttk.Combobox(add_frame, textvariable=self.role_var, values=["admin", "user"], width=28).grid(row=1, column=1, pady=5)
        
        # 按钮
        button_frame = ttk.Frame(add_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="添加用户", command=self.add_user).pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="关闭", command=self.window.destroy).pack(side=tk.LEFT, padx=10)
    
    def load_users(self):
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 加载新数据
        users = UserService.get_all_users()
        for user in users:
            self.tree.insert("", tk.END, values=(user.id, user.username, user.role, user.created_at))
    
    def add_user(self):
        user_data = {
            'username': self.username_var.get(),
            'role': self.role_var.get()
        }
        
        UserService.add_user(user_data)
        self.load_users()
        
        # 清空表单
        self.username_var.set("")
        self.role_var.set("")
