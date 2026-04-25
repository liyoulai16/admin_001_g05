import tkinter as tk
from tkinter import ttk, messagebox
from services.user_service import UserService

class LoginWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.current_user = None
        
        self.setup_window()
        self.create_login_form()
    
    def setup_window(self):
        self.root.title("库存管理系统 - 登录")
        self.root.geometry("480x580")
        self.root.resizable(False, False)
        self.root.configure(bg='#f8f9fa')
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 480) // 2
        y = (screen_height - 580) // 2
        self.root.geometry(f"480x580+{x}+{y}")
    
    def create_login_form(self):
        main_frame = tk.Frame(self.root, bg='#f8f9fa')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)
        
        title_frame = tk.Frame(main_frame, bg='#f8f9fa')
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        icon_label = tk.Label(title_frame, text="📦", font=('Segoe UI Emoji', 52), bg='#f8f9fa')
        icon_label.pack(pady=(0, 8))
        
        title_label = tk.Label(title_frame, text="库存管理系统", 
                                font=('Microsoft YaHei UI', 20, 'bold'), 
                                bg='#f8f9fa', fg='#2c3e50')
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame, text="Inventory Management System",
                                   font=('Microsoft YaHei UI', 10),
                                   bg='#f8f9fa', fg='#7f8c8d')
        subtitle_label.pack(pady=(5, 0))
        
        form_frame = tk.Frame(main_frame, bg='white', relief=tk.SOLID, bd=1)
        form_frame.pack(fill=tk.X, pady=(0, 15), padx=5)
        
        inner_form = tk.Frame(form_frame, bg='white')
        inner_form.pack(fill=tk.X, padx=35, pady=30)
        
        tk.Label(inner_form, text="用户名", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg='white', fg='#34495e').pack(anchor=tk.W, pady=(0, 8))
        
        self.username_var = tk.StringVar()
        username_container = tk.Frame(inner_form, bg='#ecf0f1', relief=tk.SOLID, bd=1)
        username_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(username_container, text="👤", font=('Segoe UI Emoji', 16), 
                 bg='#ecf0f1', fg='#3498db').pack(side=tk.LEFT, padx=(12, 8), pady=10)
        
        username_entry = tk.Entry(username_container, textvariable=self.username_var, 
                                    font=('Microsoft YaHei UI', 11),
                                    bg='#ecf0f1', fg='#2c3e50',
                                    relief=tk.FLAT, insertbackground='#3498db')
        username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=10)
        username_entry.focus_set()
        
        tk.Label(inner_form, text="密  码", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg='white', fg='#34495e').pack(anchor=tk.W, pady=(0, 8))
        
        self.password_var = tk.StringVar()
        password_container = tk.Frame(inner_form, bg='#ecf0f1', relief=tk.SOLID, bd=1)
        password_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(password_container, text="🔒", font=('Segoe UI Emoji', 16), 
                 bg='#ecf0f1', fg='#3498db').pack(side=tk.LEFT, padx=(12, 8), pady=10)
        
        password_entry = tk.Entry(password_container, textvariable=self.password_var, 
                                    show='●', font=('Microsoft YaHei UI', 11),
                                    bg='#ecf0f1', fg='#2c3e50',
                                    relief=tk.FLAT, insertbackground='#3498db')
        password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=10)
        
        tk.Label(inner_form, text="登录角色", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg='white', fg='#34495e').pack(anchor=tk.W, pady=(0, 10))
        
        self.role_var = tk.StringVar(value='user')
        role_container = tk.Frame(inner_form, bg='white')
        role_container.pack(fill=tk.X, pady=(0, 20))
        
        admin_frame = tk.Frame(role_container, bg='white')
        admin_frame.pack(side=tk.LEFT, padx=(0, 30))
        
        admin_radio = tk.Radiobutton(admin_frame, text=" 管理员", 
                                        variable=self.role_var, value='admin',
                                        font=('Microsoft YaHei UI', 10),
                                        bg='white', fg='#555555',
                                        selectcolor='#3498db',
                                        activebackground='white', activeforeground='#2c3e50',
                                        cursor='hand2')
        admin_radio.pack(anchor=tk.W)
        
        user_frame = tk.Frame(role_container, bg='white')
        user_frame.pack(side=tk.LEFT)
        
        user_radio = tk.Radiobutton(user_frame, text=" 普通用户", 
                                       variable=self.role_var, value='user',
                                       font=('Microsoft YaHei UI', 10),
                                       bg='white', fg='#555555',
                                       selectcolor='#3498db',
                                       activebackground='white', activeforeground='#2c3e50',
                                       cursor='hand2')
        user_radio.pack(anchor=tk.W)
        
        login_btn = tk.Button(inner_form, text="登  录", 
                               font=('Microsoft YaHei UI', 12, 'bold'),
                               bg='#3498db', fg='white',
                               activebackground='#2980b9', activeforeground='white',
                               relief=tk.FLAT, cursor='hand2',
                               command=self.do_login,
                               padx=20, pady=12)
        login_btn.pack(fill=tk.X, pady=(5, 0))
        
        login_btn.bind('<Enter>', lambda e: login_btn.config(bg='#2980b9'))
        login_btn.bind('<Leave>', lambda e: login_btn.config(bg='#3498db'))
        
        info_frame = tk.Frame(main_frame, bg='#f8f9fa')
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(info_frame, text="默认登录账户:", 
                 font=('Microsoft YaHei UI', 9, 'bold'),
                 bg='#f8f9fa', fg='#2c3e50').pack(anchor=tk.W, pady=(0, 5))
        
        admin_info = tk.Frame(info_frame, bg='#f8f9fa')
        admin_info.pack(fill=tk.X, pady=2)
        tk.Label(admin_info, text="👑 管理员: ", 
                 font=('Microsoft YaHei UI', 9),
                 bg='#f8f9fa', fg='#e67e22').pack(side=tk.LEFT)
        tk.Label(admin_info, text="admin / admin123", 
                 font=('Consolas', 9),
                 bg='#f8f9fa', fg='#555555').pack(side=tk.LEFT)
        
        user_info = tk.Frame(info_frame, bg='#f8f9fa')
        user_info.pack(fill=tk.X, pady=2)
        tk.Label(user_info, text="👤 普通用户: ", 
                 font=('Microsoft YaHei UI', 9),
                 bg='#f8f9fa', fg='#3498db').pack(side=tk.LEFT)
        tk.Label(user_info, text="user / user123", 
                 font=('Consolas', 9),
                 bg='#f8f9fa', fg='#555555').pack(side=tk.LEFT)
        
        self.root.bind('<Return>', lambda e: self.do_login())
    
    def do_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get()
        selected_role = self.role_var.get()
        
        if not username:
            messagebox.showwarning("提示", "请输入用户名", parent=self.root)
            return
        
        if not password:
            messagebox.showwarning("提示", "请输入密码", parent=self.root)
            return
        
        user = UserService.authenticate(username, password)
        
        if user:
            if user.role != selected_role:
                role_name = "管理员" if selected_role == "admin" else "普通用户"
                messagebox.showerror("登录失败", f"该账户不是{role_name}账户", parent=self.root)
                return
            
            self.current_user = user
            messagebox.showinfo("登录成功", f"欢迎, {user.username}!\n\n您已以{'管理员' if user.role == 'admin' else '普通用户'}身份登录", parent=self.root)
            self.on_login_success(user)
        else:
            messagebox.showerror("登录失败", "用户名或密码错误", parent=self.root)
