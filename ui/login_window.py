import tkinter as tk
from tkinter import ttk, messagebox
from services.user_service import UserService

class LoginWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.current_user = None
        
        self.setup_styles()
        self.create_login_form()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Login.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground='#333333')
        
        style.configure('Login.Title.TLabel',
                       font=('Microsoft YaHei UI', 18, 'bold'),
                       foreground='#2c3e50')
        
        style.configure('Login.Subtitle.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground='#7f8c8d')
        
        style.configure('Login.TButton',
                       font=('Microsoft YaHei UI', 11, 'bold'),
                       padding=10)
        
        style.configure('Login.TEntry',
                       padding=8,
                       font=('Microsoft YaHei UI', 10))
        
        style.configure('Role.TRadiobutton',
                       font=('Microsoft YaHei UI', 10),
                       padding=5)
    
    def create_login_form(self):
        self.root.title("库存管理系统 - 登录")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        self.root.configure(bg='#f5f6fa')
        
        main_frame = tk.Frame(self.root, bg='#f5f6fa')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        title_frame = tk.Frame(main_frame, bg='#f5f6fa')
        title_frame.pack(fill=tk.X, pady=(0, 30))
        
        icon_label = tk.Label(title_frame, text="📦", font=('Segoe UI Emoji', 48), bg='#f5f6fa')
        icon_label.pack(pady=(0, 10))
        
        title_label = tk.Label(title_frame, text="库存管理系统", 
                                font=('Microsoft YaHei UI', 18, 'bold'), 
                                bg='#f5f6fa', fg='#2c3e50')
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Inventory Management System",
                                   font=('Microsoft YaHei UI', 9),
                                   bg='#f5f6fa', fg='#7f8c8d')
        subtitle_label.pack(pady=(5, 0))
        
        form_frame = tk.Frame(main_frame, bg='white', relief=tk.RIDGE, bd=1)
        form_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        form_frame.pack_propagate(False)
        
        inner_form = tk.Frame(form_frame, bg='white')
        inner_form.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        tk.Label(inner_form, text="用户名:", 
                 font=('Microsoft YaHei UI', 10), 
                 bg='white', fg='#333333').pack(anchor=tk.W, pady=(0, 5))
        
        self.username_var = tk.StringVar()
        username_frame = tk.Frame(inner_form, bg='white')
        username_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(username_frame, text="👤", font=('Segoe UI Emoji', 14), 
                 bg='white', fg='#95a5a6').pack(side=tk.LEFT, padx=(0, 5))
        
        username_entry = ttk.Entry(username_frame, textvariable=self.username_var, 
                                    font=('Microsoft YaHei UI', 10), width=25)
        username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        username_entry.focus_set()
        
        tk.Label(inner_form, text="密  码:", 
                 font=('Microsoft YaHei UI', 10), 
                 bg='white', fg='#333333').pack(anchor=tk.W, pady=(0, 5))
        
        self.password_var = tk.StringVar()
        password_frame = tk.Frame(inner_form, bg='white')
        password_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(password_frame, text="🔒", font=('Segoe UI Emoji', 14), 
                 bg='white', fg='#95a5a6').pack(side=tk.LEFT, padx=(0, 5))
        
        password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                    show='●', font=('Microsoft YaHei UI', 10), width=25)
        password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        tk.Label(inner_form, text="登录角色:", 
                 font=('Microsoft YaHei UI', 10), 
                 bg='white', fg='#333333').pack(anchor=tk.W, pady=(0, 10))
        
        role_frame = tk.Frame(inner_form, bg='white')
        role_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.role_var = tk.StringVar(value='user')
        
        admin_radio = ttk.Radiobutton(role_frame, text="管理员", 
                                        variable=self.role_var, value='admin')
        admin_radio.pack(side=tk.LEFT, padx=(0, 20))
        
        user_radio = ttk.Radiobutton(role_frame, text="普通用户", 
                                       variable=self.role_var, value='user')
        user_radio.pack(side=tk.LEFT)
        
        login_btn = tk.Button(inner_form, text="登 录", 
                               font=('Microsoft YaHei UI', 11, 'bold'),
                               bg='#3498db', fg='white',
                               activebackground='#2980b9', activeforeground='white',
                               relief=tk.FLAT, cursor='hand2',
                               command=self.do_login)
        login_btn.pack(fill=tk.X, ipady=10)
        
        info_frame = tk.Frame(main_frame, bg='#f5f6fa')
        info_frame.pack(fill=tk.X)
        
        tk.Label(info_frame, text="默认账户:", 
                 font=('Microsoft YaHei UI', 9),
                 bg='#f5f6fa', fg='#95a5a6').pack(anchor=tk.W)
        
        tk.Label(info_frame, text="管理员: admin / admin123",
                 font=('Microsoft YaHei UI', 9),
                 bg='#f5f6fa', fg='#7f8c8d').pack(anchor=tk.W)
        
        tk.Label(info_frame, text="普通用户: user / user123",
                 font=('Microsoft YaHei UI', 9),
                 bg='#f5f6fa', fg='#7f8c8d').pack(anchor=tk.W)
        
        self.root.bind('<Return>', lambda e: self.do_login())
    
    def do_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        selected_role = self.role_var.get()
        
        if not username:
            messagebox.showwarning("提示", "请输入用户名")
            return
        
        if not password:
            messagebox.showwarning("提示", "请输入密码")
            return
        
        user = UserService.authenticate(username, password)
        
        if user:
            if user.role != selected_role:
                role_name = "管理员" if selected_role == "admin" else "普通用户"
                messagebox.showerror("登录失败", f"该账户不是{role_name}账户")
                return
            
            self.current_user = user
            messagebox.showinfo("登录成功", f"欢迎, {user.username}!\n您已以{'管理员' if user.role == 'admin' else '普通用户'}身份登录")
            self.on_login_success(user)
        else:
            messagebox.showerror("登录失败", "用户名或密码错误")
