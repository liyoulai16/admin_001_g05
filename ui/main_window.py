import tkinter as tk
from tkinter import ttk, messagebox
from .item_form import ItemForm, ItemEditForm
from .user_form import UserForm
from .category_form import CategoryForm
from services.inventory_service import InventoryService
from services.category_service import CategoryService

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("库存管理系统")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        self.setup_styles()
        self.create_toolbar()
        self.create_filter_bar()
        self.create_main_content()
        
        # 加载分类和物品数据
        self.categories = CategoryService.get_all_categories()
        self.load_items()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # 配置 Treeview 样式 - 表格样式
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       rowheight=30,
                       fieldbackground='white',
                       borderwidth=1,
                       relief='solid')
        
        style.configure('Custom.Treeview.Heading',
                       background='#e1e1e1',
                       foreground='black',
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=5)
        
        style.map('Custom.Treeview',
                 background=[('selected', '#0078d7')],
                 foreground=[('selected', 'white')])
        
        # 配置按钮样式
        style.configure('Action.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=8)
        
        style.configure('Toolbar.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=5)
        
        # 配置标签页样式
        style.configure('TNotebook',
                       background='#f0f0f0')
        style.configure('TNotebook.Tab',
                       padding=[15, 5],
                       font=('Microsoft YaHei UI', 10))
        
        # 配置标签样式
        style.configure('Title.TLabel',
                       font=('Microsoft YaHei UI', 12, 'bold'),
                       foreground='#333333')
        
        style.configure('Filter.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground='#555555')
        
        # 添加网格线效果
        style.layout('Custom.Treeview', [
            ('Custom.Treeview.treearea', {'sticky': 'nswe'})
        ])
    
    def create_toolbar(self):
        toolbar_frame = ttk.Frame(self.root, padding="10 5 10 5")
        toolbar_frame.pack(fill=tk.X, side=tk.TOP)
        
        # 物品操作按钮
        ttk.Button(toolbar_frame, text="添加物品", 
                  command=self.open_add_item_form,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(toolbar_frame, text="编辑物品", 
                  command=self.open_edit_item_form,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(toolbar_frame, text="删除物品", 
                  command=self.delete_selected_item,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        # 分隔线
        ttk.Separator(toolbar_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        # 分类管理按钮
        ttk.Button(toolbar_frame, text="分类管理", 
                  command=self.open_category_form,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Separator(toolbar_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        # 用户管理按钮
        ttk.Button(toolbar_frame, text="用户管理", 
                  command=self.open_user_form,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Separator(toolbar_frame, orient=tk.VERTICAL).pack(side=tk.LEFT, padx=10, fill=tk.Y)
        
        # 刷新按钮
        ttk.Button(toolbar_frame, text="刷新", 
                  command=self.refresh_all,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
    
    def create_filter_bar(self):
        filter_frame = ttk.Frame(self.root, padding="10 5 10 5")
        filter_frame.pack(fill=tk.X, side=tk.TOP)
        
        # 分类筛选标签
        ttk.Label(filter_frame, text="分类筛选:", 
                 style='Filter.TLabel').pack(side=tk.LEFT, padx=5)
        
        # 分类下拉框
        self.category_filter_var = tk.StringVar(value="全部")
        self.category_combo = ttk.Combobox(filter_frame, 
                                           textvariable=self.category_filter_var,
                                           state='readonly',
                                           width=15)
        self.category_combo.pack(side=tk.LEFT, padx=5)
        self.update_category_combo()
        self.category_combo.bind('<<ComboboxSelected>>', self.on_category_filter_change)
        
        # 搜索框
        ttk.Label(filter_frame, text="搜索:", 
                 style='Filter.TLabel').pack(side=tk.LEFT, padx=15)
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(filter_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(filter_frame, text="搜索", 
                  command=self.search_items,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(filter_frame, text="清除", 
                  command=self.clear_search,
                  style='Toolbar.TButton').pack(side=tk.LEFT, padx=5)
    
    def update_category_combo(self):
        categories = CategoryService.get_all_categories()
        category_names = ["全部"] + [cat.name for cat in categories]
        self.category_combo['values'] = category_names
    
    def create_main_content(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 物品列表标签
        title_label = ttk.Label(main_frame, text="物品列表", style='Title.TLabel')
        title_label.pack(anchor=tk.W, pady=(0, 10))
        
        # 创建 Treeview 容器
        tree_container = ttk.Frame(main_frame)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        # 创建列
        columns = ("id", "name", "category", "quantity", "price", "location")
        self.tree = ttk.Treeview(tree_container, 
                                 columns=columns, 
                                 show="headings",
                                 style='Custom.Treeview',
                                 selectmode='browse')
        
        # 设置列标题
        self.tree.heading("id", text="ID", anchor=tk.CENTER)
        self.tree.heading("name", text="名称", anchor=tk.CENTER)
        self.tree.heading("category", text="类别", anchor=tk.CENTER)
        self.tree.heading("quantity", text="数量", anchor=tk.CENTER)
        self.tree.heading("price", text="价格", anchor=tk.CENTER)
        self.tree.heading("location", text="位置", anchor=tk.CENTER)
        
        # 设置列宽和对齐方式
        self.tree.column("id", width=60, anchor=tk.CENTER, stretch=False)
        self.tree.column("name", width=200, anchor=tk.W, stretch=True)
        self.tree.column("category", width=120, anchor=tk.CENTER, stretch=False)
        self.tree.column("quantity", width=80, anchor=tk.CENTER, stretch=False)
        self.tree.column("price", width=100, anchor=tk.E, stretch=False)
        self.tree.column("location", width=180, anchor=tk.W, stretch=True)
        
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        # 添加滚动条
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(main_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        h_scrollbar.pack(fill=tk.X, pady=(5, 0))
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        # 绑定双击事件
        self.tree.bind('<Double-1>', lambda e: self.open_edit_item_form())
    
    def load_items(self, category_name=None, search_text=None):
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 获取所有物品
        items = InventoryService.get_all_items_with_category()
        
        # 筛选数据
        filtered_items = items
        
        # 按分类筛选
        if category_name and category_name != "全部":
            filtered_items = [
                item for item in filtered_items 
                if item.get('category_name') == category_name
            ]
        
        # 按搜索文本筛选
        if search_text:
            search_lower = search_text.lower()
            filtered_items = [
                item for item in filtered_items
                if search_lower in item['name'].lower() or
                   search_lower in item.get('category_name', '').lower() or
                   search_lower in item['location'].lower()
            ]
        
        # 加载筛选后的数据
        for item in filtered_items:
            category_name = item.get('category_name', '未分类')
            price_str = f"¥{item['price']:.2f}"
            self.tree.insert("", tk.END, values=(
                item['id'],
                item['name'],
                category_name,
                item['quantity'],
                price_str,
                item['location']
            ), tags=())
        
        # 为奇数行添加背景色（斑马纹效果）
        for i, item_id in enumerate(self.tree.get_children()):
            if i % 2 == 1:
                self.tree.item(item_id, tags=('oddrow',))
        
        # 配置标签样式
        self.tree.tag_configure('oddrow', background='#f8f8f8')
    
    def on_category_filter_change(self, event):
        category_name = self.category_filter_var.get()
        search_text = self.search_var.get().strip()
        self.load_items(category_name, search_text)
    
    def search_items(self):
        category_name = self.category_filter_var.get()
        search_text = self.search_var.get().strip()
        self.load_items(category_name, search_text)
    
    def clear_search(self):
        self.search_var.set("")
        self.category_filter_var.set("全部")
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
        
        # 打开编辑窗口
        ItemEditForm(self.root, item_id, self.refresh_all)
    
    def delete_selected_item(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("提示", "请先选择要删除的物品")
            return
        
        item_values = self.tree.item(selected[0])['values']
        item_id = item_values[0]
        item_name = item_values[1]
        
        # 确认删除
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
    
    def open_user_form(self):
        UserForm(self.root)
    
    def refresh_all(self):
        # 刷新分类下拉框
        self.update_category_combo()
        # 刷新物品列表
        self.clear_search()
