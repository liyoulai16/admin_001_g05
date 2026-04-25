import tkinter as tk
from tkinter import ttk, messagebox
from services.user_service import UserService

class UserForm:
    def __init__(self, parent):
        self.parent = parent
        
        self.window = tk.Toplevel(parent)
        self.window.title("用户管理")
        self.window.geometry("650x550")
        self.window.minsize(600, 500)
        self.window.transient(parent)
        
        self.setup_styles()
        self.create_ui()
        self.load_users()
    
    def setup_styles(self):
        style = ttk.Style()
        
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       rowheight=28,
                       fieldbackground='white')
        
        style.configure('Custom.Treeview.Heading',
                       background='#34495e',
                       foreground='white',
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=5)
        
        style.map('Custom.Treeview',
                 background=[('selected', '#3498db')],
                 foreground=[('selected', 'white')])
        
        style.configure('Action.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=8)
        
        style.configure('Title.TLabel',
                       font=('Microsoft YaHei UI', 12, 'bold'),
                       foreground='#333333')
    
    def create_ui(self):
        main_frame = tk.Frame(self.window, bg='#ffffff')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(main_frame, bg='#34495e', pady=12)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="👥 用户管理",
                 font=('Microsoft YaHei UI', 14, 'bold'),
                 bg='#34495e', fg='white').pack()
        
        content_frame = tk.Frame(main_frame, bg='#ffffff', padx=15, pady=15)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        list_frame = tk.LabelFrame(content_frame, text="现有用户", 
                                    font=('Microsoft YaHei UI', 10, 'bold'),
                                    bg='#ffffff', fg='#2c3e50', padx=10, pady=10)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        columns = ("id", "username", "role", "created_at")
        self.tree = ttk.Treeview(list_frame, 
                                 columns=columns, 
                                 show="headings",
                                 style='Custom.Treeview',
                                 selectmode='browse')
        
        self.tree.heading("id", text="ID", anchor=tk.CENTER)
        self.tree.heading("username", text="用户名", anchor=tk.W)
        self.tree.heading("role", text="角色", anchor=tk.CENTER)
        self.tree.heading("created_at", text="创建时间", anchor=tk.W)
        
        self.tree.column("id", width=50, anchor=tk.CENTER, stretch=False)
        self.tree.column("username", width=150, anchor=tk.W, stretch=True)
        self.tree.column("role", width=100, anchor=tk.CENTER, stretch=False)
        self.tree.column("created_at", width=180, anchor=tk.W, stretch=False)
        
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        v_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        add_frame = tk.LabelFrame(content_frame, text="添加/编辑用户", 
                                    font=('Microsoft YaHei UI', 10, 'bold'),
                                    bg='#ffffff', fg='#2c3e50', padx=15, pady=15)
        add_frame.pack(fill=tk.X)
        
        form_inner = tk.Frame(add_frame, bg='#ffffff')
        form_inner.pack(fill=tk.X)
        
        row = 0
        
        tk.Label(form_inner, text="用户名:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=8, padx=(0, 10))
        self.username_var = tk.StringVar()
        ttk.Entry(form_inner, textvariable=self.username_var, width=25, 
                  font=('Microsoft YaHei UI', 10)).grid(row=row, column=1, pady=8, padx=(0, 15))
        
        tk.Label(form_inner, text="密  码:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=2, sticky=tk.W, pady=8, padx=(0, 10))
        self.password_var = tk.StringVar()
        ttk.Entry(form_inner, textvariable=self.password_var, show='●', width=25,
                  font=('Microsoft YaHei UI', 10)).grid(row=row, column=3, pady=8)
        row += 1
        
        tk.Label(form_inner, text="角  色:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=8, padx=(0, 10))
        self.role_var = tk.StringVar()
        role_combo = ttk.Combobox(form_inner, textvariable=self.role_var, 
                                   values=["admin", "user"], 
                                   state='readonly', width=23,
                                   font=('Microsoft YaHei UI', 10))
        role_combo.grid(row=row, column=1, pady=8, padx=(0, 15))
        role_combo.current(1)
        
        self.editing_user_id = None
        
        button_frame = tk.Frame(add_frame, bg='#ffffff')
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        btn_style = {'font': ('Microsoft YaHei UI', 10), 'padx': 20, 'pady': 6, 
                     'relief': tk.FLAT, 'cursor': 'hand2'}
        
        self.add_btn = tk.Button(button_frame, text="➕ 添加用户",
                                 command=self.add_user,
                                 bg='#3498db', fg='white',
                                 activebackground='#2980b9', activeforeground='white',
                                 **btn_style)
        self.add_btn.pack(side=tk.LEFT, padx=5)
        
        self.edit_btn = tk.Button(button_frame, text="✏️ 保存修改",
                                  command=self.update_user,
                                  bg='#f39c12', fg='white',
                                  activebackground='#e67e22', activeforeground='white',
                                  state=tk.DISABLED,
                                  **btn_style)
        self.edit_btn.pack(side=tk.LEFT, padx=5)
        
        self.delete_btn = tk.Button(button_frame, text="🗑️ 删除用户",
                                    command=self.delete_user,
                                    bg='#e74c3c', fg='white',
                                    activebackground='#c0392b', activeforeground='white',
                                    state=tk.DISABLED,
                                    **btn_style)
        self.delete_btn.pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="🔄 刷新",
                  command=self.refresh,
                  bg='#95a5a6', fg='white',
                  activebackground='#7f8c8d', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="❌ 关闭",
                  command=self.window.destroy,
                  bg='#7f8c8d', fg='white',
                  activebackground='#6c7a7d', activeforeground='white',
                  **btn_style).pack(side=tk.RIGHT, padx=5)
        
        form_inner.columnconfigure(1, weight=1)
        form_inner.columnconfigure(3, weight=1)
    
    def load_users(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        users = UserService.get_all_users()
        for user in users:
            role_text = "管理员" if user.role == "admin" else "普通用户"
            self.tree.insert("", tk.END, values=(user.id, user.username, role_text, user.created_at))
        
        for i, item_id in enumerate(self.tree.get_children()):
            if i % 2 == 1:
                self.tree.item(item_id, tags=('oddrow',))
        
        self.tree.tag_configure('oddrow', background='#f8f9fa')
    
    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item_values = self.tree.item(selected[0])['values']
            user_id = item_values[0]
            username = item_values[1]
            role_display = item_values[2]
            
            role = "admin" if role_display == "管理员" else "user"
            
            self.username_var.set(username)
            self.role_var.set(role)
            self.password_var.set("")
            self.editing_user_id = user_id
            
            self.add_btn.config(state=tk.DISABLED)
            self.edit_btn.config(state=tk.NORMAL)
            self.delete_btn.config(state=tk.NORMAL)
        else:
            self.clear_form()
    
    def clear_form(self):
        self.username_var.set("")
        self.password_var.set("")
        self.role_var.set("user")
        self.editing_user_id = None
        
        self.add_btn.config(state=tk.NORMAL)
        self.edit_btn.config(state=tk.DISABLED)
        self.delete_btn.config(state=tk.DISABLED)
        
        self.tree.selection_remove(self.tree.selection())
    
    def add_user(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        role = self.role_var.get()
        
        if not username:
            messagebox.showwarning("提示", "请输入用户名")
            return
        
        if not password:
            messagebox.showwarning("提示", "请输入密码")
            return
        
        if len(password) < 4:
            messagebox.showwarning("提示", "密码长度至少4位")
            return
        
        existing_user = UserService.get_user_by_username(username)
        if existing_user:
            messagebox.showwarning("提示", "用户名已存在")
            return
        
        user_data = {
            'username': username,
            'password': password,
            'role': role
        }
        
        try:
            UserService.add_user(user_data)
            messagebox.showinfo("成功", "用户添加成功")
            self.load_users()
            self.clear_form()
        except Exception as e:
            messagebox.showerror("错误", f"添加失败: {str(e)}")
    
    def update_user(self):
        if not self.editing_user_id:
            return
        
        username = self.username_var.get().strip()
        password = self.password_var.get()
        role = self.role_var.get()
        
        if not username:
            messagebox.showwarning("提示", "请输入用户名")
            return
        
        user_data = {
            'username': username,
            'role': role
        }
        
        if password:
            if len(password) < 4:
                messagebox.showwarning("提示", "密码长度至少4位")
                return
            user_data['password'] = password
        
        try:
            if UserService.update_user(self.editing_user_id, user_data):
                messagebox.showinfo("成功", "用户更新成功")
                self.load_users()
                self.clear_form()
            else:
                messagebox.showerror("错误", "更新失败")
        except Exception as e:
            messagebox.showerror("错误", f"更新失败: {str(e)}")
    
    def delete_user(self):
        if not self.editing_user_id:
            return
        
        selected = self.tree.selection()
        if not selected:
            return
        
        item_values = self.tree.item(selected[0])['values']
        username = item_values[1]
        
        if self.editing_user_id == 1 or username == 'admin':
            messagebox.showwarning("提示", "不能删除默认管理员账户")
            return
        
        confirm = messagebox.askyesno("确认删除", 
                                       f"确定要删除用户 \"{username}\" 吗？")
        if confirm:
            if UserService.delete_user(self.editing_user_id):
                messagebox.showinfo("成功", "用户删除成功")
                self.load_users()
                self.clear_form()
            else:
                messagebox.showerror("错误", "删除失败")
    
    def refresh(self):
        self.load_users()
        self.clear_form()
