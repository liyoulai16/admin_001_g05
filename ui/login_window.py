import tkinter as tk
from tkinter import ttk, messagebox
from services.user_service import UserService
from utils.theme_manager import theme_manager

class LoginWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.on_login_success = on_login_success
        self.current_user = None
        
        theme_manager.register_callback(self.on_theme_changed)
        
        self.setup_window()
        self.create_login_form()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_closing(self):
        theme_manager.unregister_callback(self.on_theme_changed)
        self.root.destroy()
    
    def on_theme_changed(self):
        self.refresh_ui()
    
    def refresh_ui(self):
        theme = theme_manager.get_theme()
        
        self.root.configure(bg=theme['bg'])
        
        if hasattr(self, 'main_frame'):
            self.main_frame.configure(bg=theme['bg'])
        
        if hasattr(self, 'title_frame'):
            self.title_frame.configure(bg=theme['bg'])
            
            for widget in self.title_frame.winfo_children():
                if isinstance(widget, tk.Label):
                    fg = theme['fg'] if 'fg' in str(widget.cget('text')) else theme['fg_muted']
                    if '库存管理系统' in str(widget.cget('text')):
                        widget.configure(bg=theme['bg'], fg=theme['fg'])
                    else:
                        widget.configure(bg=theme['bg'], fg=theme['fg_muted'])
        
        if hasattr(self, 'form_frame'):
            self.form_frame.configure(bg=theme['card_bg'])
        
        if hasattr(self, 'inner_form'):
            self.inner_form.configure(bg=theme['card_bg'])
            
            for widget in self.inner_form.winfo_children():
                if isinstance(widget, tk.Label):
                    widget.configure(bg=theme['card_bg'], fg=theme['fg'])
                elif isinstance(widget, tk.Frame):
                    if hasattr(widget, 'is_input_container'):
                        widget.configure(bg=theme['input_bg'])
                        for child in widget.winfo_children():
                            if isinstance(child, tk.Label):
                                child.configure(bg=theme['input_bg'], fg=theme['accent'])
                            elif isinstance(child, (tk.Entry, tk.Spinbox)):
                                child.configure(bg=theme['input_bg'], fg=theme['input_fg'])
        
        if hasattr(self, 'info_frame'):
            self.info_frame.configure(bg=theme['bg'])
            for widget in self.info_frame.winfo_children():
                if isinstance(widget, tk.Label):
                    widget.configure(bg=theme['bg'])
    
    def setup_window(self):
        theme = theme_manager.get_theme()
        
        self.root.title("库存管理系统 - 登录")
        self.root.geometry("520x680")
        self.root.resizable(False, False)
        self.root.configure(bg=theme['bg'])
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 520) // 2
        y = (screen_height - 680) // 2
        self.root.geometry(f"520x680+{x}+{y}")
    
    def create_login_form(self):
        theme = theme_manager.get_theme()
        
        self.main_frame = tk.Frame(self.root, bg=theme['bg'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)
        
        self.title_frame = tk.Frame(self.main_frame, bg=theme['bg'])
        self.title_frame.pack(fill=tk.X, pady=(0, 25))
        
        icon_label = tk.Label(self.title_frame, text="📦", font=('Segoe UI Emoji', 56), bg=theme['bg'])
        icon_label.pack(pady=(0, 8))
        
        title_label = tk.Label(self.title_frame, text="库存管理系统", 
                                font=('Microsoft YaHei UI', 22, 'bold'), 
                                bg=theme['bg'], fg=theme['fg'])
        title_label.pack()
        
        subtitle_label = tk.Label(self.title_frame, text="Inventory Management System",
                                   font=('Microsoft YaHei UI', 10),
                                   bg=theme['bg'], fg=theme['fg_muted'])
        subtitle_label.pack(pady=(5, 0))
        
        self.form_frame = tk.Frame(self.main_frame, bg=theme['card_bg'], relief=tk.SOLID, bd=1)
        self.form_frame.pack(fill=tk.X, pady=(0, 15), padx=5)
        
        self.inner_form = tk.Frame(self.form_frame, bg=theme['card_bg'])
        self.inner_form.pack(fill=tk.X, padx=35, pady=30)
        
        tk.Label(self.inner_form, text="用户名", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg=theme['card_bg'], fg=theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        self.username_var = tk.StringVar()
        username_container = tk.Frame(self.inner_form, bg=theme['input_bg'], relief=tk.SOLID, bd=1)
        username_container.is_input_container = True
        username_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(username_container, text="👤", font=('Segoe UI Emoji', 16), 
                 bg=theme['input_bg'], fg=theme['accent']).pack(side=tk.LEFT, padx=(12, 8), pady=12)
        
        username_entry = tk.Entry(username_container, textvariable=self.username_var, 
                                    font=('Microsoft YaHei UI', 11),
                                    bg=theme['input_bg'], fg=theme['input_fg'],
                                    relief=tk.FLAT, insertbackground=theme['accent'])
        username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=12)
        username_entry.focus_set()
        
        tk.Label(self.inner_form, text="密  码", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg=theme['card_bg'], fg=theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        self.password_var = tk.StringVar()
        password_container = tk.Frame(self.inner_form, bg=theme['input_bg'], relief=tk.SOLID, bd=1)
        password_container.is_input_container = True
        password_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(password_container, text="🔒", font=('Segoe UI Emoji', 16), 
                 bg=theme['input_bg'], fg=theme['accent']).pack(side=tk.LEFT, padx=(12, 8), pady=12)
        
        password_entry = tk.Entry(password_container, textvariable=self.password_var, 
                                    show='●', font=('Microsoft YaHei UI', 11),
                                    bg=theme['input_bg'], fg=theme['input_fg'],
                                    relief=tk.FLAT, insertbackground=theme['accent'])
        password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=12)
        
        tk.Label(self.inner_form, text="登录角色", 
                 font=('Microsoft YaHei UI', 11, 'bold'), 
                 bg=theme['card_bg'], fg=theme['fg']).pack(anchor=tk.W, pady=(0, 15))
        
        self.role_var = tk.StringVar(value='user')
        role_container = tk.Frame(self.inner_form, bg=theme['card_bg'])
        role_container.pack(fill=tk.X, pady=(0, 25))
        
        admin_frame = tk.Frame(role_container, bg=theme['card_bg'])
        admin_frame.pack(side=tk.LEFT, padx=(0, 60))
        
        admin_radio = tk.Radiobutton(admin_frame, text=" 管理员", 
                                        variable=self.role_var, value='admin',
                                        font=('Microsoft YaHei UI', 11),
                                        bg=theme['card_bg'], fg=theme['fg_secondary'],
                                        selectcolor=theme['accent'],
                                        activebackground=theme['card_bg'], activeforeground=theme['fg'],
                                        cursor='hand2',
                                        indicatoron=1)
        admin_radio.pack(anchor=tk.W, pady=5)
        
        user_frame = tk.Frame(role_container, bg=theme['card_bg'])
        user_frame.pack(side=tk.LEFT)
        
        user_radio = tk.Radiobutton(user_frame, text=" 普通用户", 
                                       variable=self.role_var, value='user',
                                       font=('Microsoft YaHei UI', 11),
                                       bg=theme['card_bg'], fg=theme['fg_secondary'],
                                       selectcolor=theme['accent'],
                                       activebackground=theme['card_bg'], activeforeground=theme['fg'],
                                       cursor='hand2',
                                       indicatoron=1)
        user_radio.pack(anchor=tk.W, pady=5)
        
        self.login_btn = tk.Button(self.inner_form, text="登  录", 
                               font=('Microsoft YaHei UI', 13, 'bold'),
                               bg=theme['accent'], fg='white',
                               activebackground=theme['accent_hover'], activeforeground='white',
                               relief=tk.FLAT, cursor='hand2',
                               command=self.do_login,
                               padx=25, pady=18, height=1)
        self.login_btn.pack(fill=tk.X, pady=(5, 0))
        
        self.login_btn.bind('<Enter>', lambda e: self.login_btn.config(bg=theme['accent_hover']))
        self.login_btn.bind('<Leave>', lambda e: self.login_btn.config(bg=theme['accent']))
        
        theme_btn_frame = tk.Frame(self.inner_form, bg=theme['card_bg'])
        theme_btn_frame.pack(fill=tk.X, pady=(15, 0))
        
        theme_icon = "🌙 深色主题" if theme_manager.is_light() else "☀️ 浅色主题"
        self.theme_btn = tk.Button(theme_btn_frame, text=theme_icon,
                                   font=('Microsoft YaHei UI', 9),
                                   bg=theme['purple'], fg='white',
                                   activebackground='#8e44ad', activeforeground='white',
                                   relief=tk.FLAT, cursor='hand2',
                                   command=self.toggle_theme,
                                   padx=12, pady=4)
        self.theme_btn.pack(side=tk.RIGHT)
        
        self.info_frame = tk.Frame(self.main_frame, bg=theme['bg'])
        self.info_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(self.info_frame, text="默认登录账户:", 
                 font=('Microsoft YaHei UI', 10, 'bold'),
                 bg=theme['bg'], fg=theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        admin_info = tk.Frame(self.info_frame, bg=theme['bg'])
        admin_info.pack(fill=tk.X, pady=2)
        tk.Label(admin_info, text="👑 管理员: ", 
                 font=('Microsoft YaHei UI', 9),
                 bg=theme['bg'], fg=theme['warning']).pack(side=tk.LEFT)
        tk.Label(admin_info, text="admin / admin123", 
                 font=('Consolas', 9),
                 bg=theme['bg'], fg=theme['fg_secondary']).pack(side=tk.LEFT)
        
        user_info = tk.Frame(self.info_frame, bg=theme['bg'])
        user_info.pack(fill=tk.X, pady=2)
        tk.Label(user_info, text="👤 普通用户: ", 
                 font=('Microsoft YaHei UI', 9),
                 bg=theme['bg'], fg=theme['accent']).pack(side=tk.LEFT)
        tk.Label(user_info, text="user / user123", 
                 font=('Consolas', 9),
                 bg=theme['bg'], fg=theme['fg_secondary']).pack(side=tk.LEFT)
        
        self.root.bind('<Return>', lambda e: self.do_login())
    
    def toggle_theme(self):
        theme_manager.toggle_theme()
        theme = theme_manager.get_theme()
        theme_icon = "🌙 深色主题" if theme_manager.is_light() else "☀️ 浅色主题"
        self.theme_btn.config(text=theme_icon)
    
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
            theme_manager.unregister_callback(self.on_theme_changed)
            self.on_login_success(user)
        else:
            messagebox.showerror("登录失败", "用户名或密码错误", parent=self.root)
