import tkinter as tk
from tkinter import ttk, messagebox
from .item_form import ItemForm, ItemEditForm
from .user_form import UserForm
from .category_form import CategoryForm
from .location_form import LocationForm
from services.inventory_service import InventoryService
from services.category_service import CategoryService
from services.location_service import LocationService

class MainWindow:
    def __init__(self, root, current_user=None):
        self.root = root
        self.current_user = current_user
        
        self.root.title("库存管理系统")
        self.root.geometry("1100x750")
        self.root.minsize(900, 650)
        
        self.setup_styles()
        self.create_menu_bar()
        self.create_toolbar()
        self.create_filter_bar()
        self.create_main_content()
        self.create_status_bar()
        
        self.categories = CategoryService.get_all_categories()
        self.locations = LocationService.get_all_locations()
        self.load_items()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       rowheight=32,
                       fieldbackground='white',
                       borderwidth=1,
                       relief='solid')
        
        style.configure('Custom.Treeview.Heading',
                       background='#3498db',
                       foreground='white',
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=8,
                       relief='flat')
        
        style.map('Custom.Treeview',
                 background=[('selected', '#2980b9'), ('!selected', 'white')],
                 foreground=[('selected', 'white')])
        
        style.configure('Action.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=8)
        
        style.configure('Toolbar.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=6)
        
        style.configure('TNotebook',
                       background='#f8f9fa')
        style.configure('TNotebook.Tab',
                       padding=[15, 5],
                       font=('Microsoft YaHei UI', 10))
        
        style.configure('Title.TLabel',
                       font=('Microsoft YaHei UI', 14, 'bold'),
                       foreground='#2c3e50')
        
        style.configure('Filter.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground='#555555')
        
        style.configure('Status.TLabel',
                       font=('Microsoft YaHei UI', 9),
                       foreground='#7f8c8d')
        
        style.layout('Custom.Treeview', [
            ('Custom.Treeview.treearea', {'sticky': 'nswe'})
        ])
    
    def create_menu_bar(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="文件", menu=file_menu)
        file_menu.add_command(label="刷新", command=self.refresh_all)
        file_menu.add_separator()
        file_menu.add_command(label="退出登录", command=self.logout)
        file_menu.add_command(label="退出", command=self.root.quit)
        
        manage_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="管理", menu=manage_menu)
        
        if self.current_user and self.current_user.role == 'admin':
            manage_menu.add_command(label="分类管理", command=self.open_category_form)
            manage_menu.add_command(label="位置管理", command=self.open_location_form)
            manage_menu.add_command(label="用户管理", command=self.open_user_form)
        else:
            manage_menu.add_command(label="分类管理", command=self.open_category_form)
            manage_menu.add_command(label="位置管理", command=self.open_location_form)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="帮助", menu=help_menu)
        help_menu.add_command(label="关于", command=self.show_about)
    
    def create_toolbar(self):
        toolbar_frame = tk.Frame(self.root, bg='#ecf0f1', padx=10, pady=8)
        toolbar_frame.pack(fill=tk.X, side=tk.TOP)
        
        btn_style = {'font': ('Microsoft YaHei UI', 10), 'padx': 15, 'pady': 5, 
                     'relief': tk.FLAT, 'cursor': 'hand2'}
        
        tk.Button(toolbar_frame, text="➕ 添加物品", 
                  command=self.open_add_item_form,
                  bg='#3498db', fg='white',
                  activebackground='#2980b9', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
        
        tk.Button(toolbar_frame, text="✏️ 编辑物品", 
                  command=self.open_edit_item_form,
                  bg='#f39c12', fg='white',
                  activebackground='#e67e22', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
        
        tk.Button(toolbar_frame, text="🗑️ 删除物品", 
                  command=self.delete_selected_item,
                  bg='#e74c3c', fg='white',
                  activebackground='#c0392b', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
        
        tk.Frame(toolbar_frame, bg='#bdc3c7', width=2, height=30).pack(side=tk.LEFT, padx=15)
        
        tk.Button(toolbar_frame, text="📂 分类管理", 
                  command=self.open_category_form,
                  bg='#9b59b6', fg='white',
                  activebackground='#8e44ad', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
        
        tk.Button(toolbar_frame, text="📍 位置管理", 
                  command=self.open_location_form,
                  bg='#1abc9c', fg='white',
                  activebackground='#16a085', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
        
        if self.current_user and self.current_user.role == 'admin':
            tk.Frame(toolbar_frame, bg='#bdc3c7', width=2, height=30).pack(side=tk.LEFT, padx=15)
            tk.Button(toolbar_frame, text="👥 用户管理", 
                      command=self.open_user_form,
                      bg='#34495e', fg='white',
                      activebackground='#2c3e50', activeforeground='white',
                      **btn_style).pack(side=tk.LEFT, padx=3)
        
        tk.Frame(toolbar_frame, bg='#bdc3c7', width=2, height=30).pack(side=tk.LEFT, padx=15)
        
        tk.Button(toolbar_frame, text="🔄 刷新", 
                  command=self.refresh_all,
                  bg='#95a5a6', fg='white',
                  activebackground='#7f8c8d', activeforeground='white',
                  **btn_style).pack(side=tk.LEFT, padx=3)
    
    def create_filter_bar(self):
        filter_frame = tk.Frame(self.root, bg='#f8f9fa', padx=15, pady=10)
        filter_frame.pack(fill=tk.X, side=tk.TOP)
        
        left_frame = tk.Frame(filter_frame, bg='#f8f9fa')
        left_frame.pack(side=tk.LEFT)
        
        tk.Label(left_frame, text="🔍 筛选条件:", 
                 font=('Microsoft YaHei UI', 10, 'bold'),
                 bg='#f8f9fa', fg='#2c3e50').pack(side=tk.LEFT, padx=(0, 15))
        
        tk.Label(left_frame, text="分类:", 
                 font=('Microsoft YaHei UI', 10),
                 bg='#f8f9fa', fg='#555555').pack(side=tk.LEFT, padx=(0, 5))
        
        self.category_filter_var = tk.StringVar(value="全部")
        self.category_combo = ttk.Combobox(left_frame, 
                                           textvariable=self.category_filter_var,
                                           state='readonly',
                                           width=12,
                                           font=('Microsoft YaHei UI', 10))
        self.category_combo.pack(side=tk.LEFT, padx=(0, 15))
        self.update_category_combo()
        self.category_combo.bind('<<ComboboxSelected>>', self.on_filter_change)
        
        tk.Label(left_frame, text="位置:", 
                 font=('Microsoft YaHei UI', 10),
                 bg='#f8f9fa', fg='#555555').pack(side=tk.LEFT, padx=(0, 5))
        
        self.location_filter_var = tk.StringVar(value="全部")
        self.location_combo = ttk.Combobox(left_frame, 
                                           textvariable=self.location_filter_var,
                                           state='readonly',
                                           width=12,
                                           font=('Microsoft YaHei UI', 10))
        self.location_combo.pack(side=tk.LEFT, padx=(0, 15))
        self.update_location_combo()
        self.location_combo.bind('<<ComboboxSelected>>', self.on_filter_change)
        
        right_frame = tk.Frame(filter_frame, bg='#f8f9fa')
        right_frame.pack(side=tk.RIGHT)
        
        tk.Label(right_frame, text="搜索:", 
                 font=('Microsoft YaHei UI', 10),
                 bg='#f8f9fa', fg='#555555').pack(side=tk.LEFT, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(right_frame, textvariable=self.search_var, 
                                  width=25, font=('Microsoft YaHei UI', 10))
        search_entry.pack(side=tk.LEFT, padx=(0, 5))
        search_entry.bind('<Return>', lambda e: self.search_items())
        
        tk.Button(right_frame, text="搜索", 
                  command=self.search_items,
                  font=('Microsoft YaHei UI', 9),
                  bg='#3498db', fg='white',
                  relief=tk.FLAT, padx=12, pady=3,
                  cursor='hand2').pack(side=tk.LEFT, padx=2)
        
        tk.Button(right_frame, text="清除", 
                  command=self.clear_search,
                  font=('Microsoft YaHei UI', 9),
                  bg='#95a5a6', fg='white',
                  relief=tk.FLAT, padx=12, pady=3,
                  cursor='hand2').pack(side=tk.LEFT, padx=2)
    
    def update_category_combo(self):
        categories = CategoryService.get_all_categories()
        category_names = ["全部"] + [cat.name for cat in categories]
        self.category_combo['values'] = category_names
    
    def update_location_combo(self):
        locations = LocationService.get_all_locations()
        location_names = ["全部"] + [loc.name for loc in locations]
        self.location_combo['values'] = location_names
    
    def create_main_content(self):
        main_frame = tk.Frame(self.root, bg='#ffffff', padx=15, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_frame = tk.Frame(main_frame, bg='#ffffff')
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(title_frame, text="📋 物品列表", 
                 font=('Microsoft YaHei UI', 14, 'bold'),
                 bg='#ffffff', fg='#2c3e50').pack(side=tk.LEFT)
        
        self.item_count_label = tk.Label(title_frame, text="共 0 件物品",
                                          font=('Microsoft YaHei UI', 10),
                                          bg='#ffffff', fg='#7f8c8d')
        self.item_count_label.pack(side=tk.RIGHT)
        
        tree_container = tk.Frame(main_frame, bg='#ecf0f1', relief=tk.SOLID, bd=1)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ("id", "name", "category", "location", "quantity", "price")
        self.tree = ttk.Treeview(tree_container, 
                                 columns=columns, 
                                 show="headings",
                                 style='Custom.Treeview',
                                 selectmode='browse')
        
        self.tree.heading("id", text="ID", anchor=tk.CENTER)
        self.tree.heading("name", text="物品名称", anchor=tk.W)
        self.tree.heading("category", text="类别", anchor=tk.CENTER)
        self.tree.heading("location", text="位置", anchor=tk.CENTER)
        self.tree.heading("quantity", text="数量", anchor=tk.CENTER)
        self.tree.heading("price", text="价格", anchor=tk.E)
        
        self.tree.column("id", width=60, anchor=tk.CENTER, stretch=False)
        self.tree.column("name", width=250, anchor=tk.W, stretch=True)
        self.tree.column("category", width=120, anchor=tk.CENTER, stretch=False)
        self.tree.column("location", width=120, anchor=tk.CENTER, stretch=False)
        self.tree.column("quantity", width=80, anchor=tk.CENTER, stretch=False)
        self.tree.column("price", width=100, anchor=tk.E, stretch=False)
        
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT, padx=1, pady=1)
        
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(main_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        h_scrollbar.pack(fill=tk.X, pady=(5, 0))
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        self.tree.bind('<Double-1>', lambda e: self.open_edit_item_form())
        self.tree.bind('<ButtonRelease-1>', self.on_tree_select)
        
        self.tree.tag_configure('oddrow', background='#f8f9fa')
        self.tree.tag_configure('evenrow', background='#ffffff')
        self.tree.tag_configure('low_stock', background='#fff3cd')
        
        self.selected_item_label = None
    
    def create_status_bar(self):
        status_frame = tk.Frame(self.root, bg='#ecf0f1', relief=tk.SUNKEN, bd=1)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        user_text = ""
        if self.current_user:
            role_text = "管理员" if self.current_user.role == 'admin' else "普通用户"
            user_text = f"👤 当前用户: {self.current_user.username} ({role_text})"
        
        self.status_label = tk.Label(status_frame, text=user_text,
                                     font=('Microsoft YaHei UI', 9),
                                     bg='#ecf0f1', fg='#7f8c8d',
                                     padx=10, pady=5)
        self.status_label.pack(side=tk.LEFT)
        
        self.time_label = tk.Label(status_frame, text="",
                                   font=('Microsoft YaHei UI', 9),
                                   bg='#ecf0f1', fg='#7f8c8d',
                                   padx=10, pady=5)
        self.time_label.pack(side=tk.RIGHT)
        
        self.update_time()
    
    def update_time(self):
        from datetime import datetime
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=f"📅 {current_time}")
        self.root.after(1000, self.update_time)
    
    def on_tree_select(self, event):
        pass
    
    def load_items(self, category_name=None, location_name=None, search_text=None):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        items = InventoryService.get_all_items_with_category()
        
        filtered_items = items
        
        if category_name and category_name != "全部":
            filtered_items = [
                item for item in filtered_items 
                if item.get('category_name') == category_name
            ]
        
        if location_name and location_name != "全部":
            filtered_items = [
                item for item in filtered_items 
                if item.get('location_name') == location_name
            ]
        
        if search_text:
            search_lower = search_text.lower()
            filtered_items = [
                item for item in filtered_items
                if search_lower in item['name'].lower() or
                   search_lower in item.get('category_name', '').lower() or
                   search_lower in item.get('location_name', '').lower()
            ]
        
        for item in filtered_items:
            category_name = item.get('category_name', '未分类')
            location_name = item.get('location_name', '未指定')
            price_str = f"¥{item['price']:.2f}"
            
            tags = ()
            if item['quantity'] <= 5:
                tags = ('low_stock',)
            
            self.tree.insert("", tk.END, values=(
                item['id'],
                item['name'],
                category_name,
                location_name,
                item['quantity'],
                price_str
            ), tags=tags)
        
        for i, item_id in enumerate(self.tree.get_children()):
            current_tags = list(self.tree.item(item_id, 'tags'))
            if 'low_stock' not in current_tags:
                if i % 2 == 1:
                    self.tree.item(item_id, tags=('oddrow',))
                else:
                    self.tree.item(item_id, tags=('evenrow',))
        
        self.item_count_label.config(text=f"共 {len(filtered_items)} 件物品")
    
    def on_filter_change(self, event):
        category_name = self.category_filter_var.get()
        location_name = self.location_filter_var.get()
        search_text = self.search_var.get().strip()
        self.load_items(category_name, location_name, search_text)
    
    def search_items(self):
        category_name = self.category_filter_var.get()
        location_name = self.location_filter_var.get()
        search_text = self.search_var.get().strip()
        self.load_items(category_name, location_name, search_text)
    
    def clear_search(self):
        self.search_var.set("")
        self.category_filter_var.set("全部")
        self.location_filter_var.set("全部")
        self.load_items()
    
    def open_add_item_form(self):
        ItemForm(self.root, self.refresh_all)
    
    def open_edit_item_form(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("提示", "请先选择要编辑的物品")
            return
        
        item_values = self.tree.item(selected[0])['values']
        item_id = item_values[0]
        
        ItemEditForm(self.root, item_id, self.refresh_all)
    
    def delete_selected_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("提示", "请先选择要删除的物品")
            return
        
        item_values = self.tree.item(selected[0])['values']
        item_id = item_values[0]
        item_name = item_values[1]
        
        confirm = messagebox.askyesno("确认删除", 
                                       f"确定要删除物品 \"{item_name}\" 吗？\n此操作不可撤销。")
        if confirm:
            if InventoryService.delete_item(item_id):
                messagebox.showinfo("成功", "物品删除成功")
                self.load_items()
            else:
                messagebox.showerror("错误", "删除失败，请稍后重试")
    
    def open_category_form(self):
        CategoryForm(self.root, self.refresh_all)
    
    def open_location_form(self):
        LocationForm(self.root, self.refresh_all)
    
    def open_user_form(self):
        if self.current_user and self.current_user.role != 'admin':
            messagebox.showwarning("权限不足", "只有管理员可以访问用户管理")
            return
        UserForm(self.root)
    
    def refresh_all(self):
        self.update_category_combo()
        self.update_location_combo()
        self.clear_search()
    
    def logout(self):
        confirm = messagebox.askyesno("确认退出", "确定要退出登录吗？")
        if confirm:
            self.root.destroy()
            from main import create_login_window
            create_login_window()
    
    def show_about(self):
        about_text = """库存管理系统 v2.0

功能特点:
• 用户登录验证（管理员/普通用户）
• 物品分类管理
• 位置分类管理
• 物品增删改查
• 多条件筛选搜索

默认账户:
• 管理员: admin / admin123
• 普通用户: user / user123

© 2024 库存管理系统"""
        messagebox.showinfo("关于", about_text)
