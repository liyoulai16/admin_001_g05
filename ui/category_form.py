import tkinter as tk
from tkinter import ttk, messagebox
from services.category_service import CategoryService

class CategoryForm:
    def __init__(self, parent, refresh_callback=None):
        self.parent = parent
        self.refresh_callback = refresh_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("分类管理")
        self.window.geometry("600x500")
        self.window.minsize(500, 400)
        self.window.transient(parent)
        
        self.setup_styles()
        self.create_ui()
        self.load_categories()
    
    def setup_styles(self):
        style = ttk.Style()
        
        style.configure('Custom.Treeview',
                       background='white',
                       foreground='black',
                       rowheight=28,
                       fieldbackground='white')
        
        style.configure('Custom.Treeview.Heading',
                       background='#e1e1e1',
                       foreground='black',
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=5)
        
        style.map('Custom.Treeview',
                 background=[('selected', '#0078d7')],
                 foreground=[('selected', 'white')])
        
        style.configure('Action.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=8)
        
        style.configure('Title.TLabel',
                       font=('Microsoft YaHei UI', 12, 'bold'),
                       foreground='#333333')
    
    def create_ui(self):
        # 主容器
        main_frame = ttk.Frame(self.window, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(main_frame, text="分类管理", style='Title.TLabel')
        title_label.pack(anchor=tk.W, pady=(0, 15))
        
        # 分类列表区域
        list_frame = ttk.LabelFrame(main_frame, text="分类列表", padding="10")
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 创建 Treeview
        columns = ("id", "name", "description")
        self.tree = ttk.Treeview(list_frame, 
                                 columns=columns, 
                                 show="headings",
                                 style='Custom.Treeview',
                                 selectmode='browse')
        
        # 设置列标题
        self.tree.heading("id", text="ID", anchor=tk.CENTER)
        self.tree.heading("name", text="分类名称", anchor=tk.W)
        self.tree.heading("description", text="描述", anchor=tk.W)
        
        # 设置列宽
        self.tree.column("id", width=60, anchor=tk.CENTER, stretch=False)
        self.tree.column("name", width=150, anchor=tk.W, stretch=False)
        self.tree.column("description", width=300, anchor=tk.W, stretch=True)
        
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        
        # 添加滚动条
        v_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        # 绑定选择事件
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        # 操作按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(button_frame, text="添加分类", 
                  command=self.open_add_form,
                  style='Action.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="编辑分类", 
                  command=self.open_edit_form,
                  style='Action.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="删除分类", 
                  command=self.delete_category,
                  style='Action.TButton').pack(side=tk.LEFT, padx=5)
        
        # 添加分隔线
        ttk.Separator(main_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=10)
        
        # 底部按钮
        bottom_frame = ttk.Frame(main_frame)
        bottom_frame.pack(fill=tk.X)
        
        ttk.Button(bottom_frame, text="刷新", 
                  command=self.load_categories,
                  style='Action.TButton').pack(side=tk.LEFT, padx=5)
        
        ttk.Button(bottom_frame, text="关闭", 
                  command=self.window.destroy,
                  style='Action.TButton').pack(side=tk.RIGHT, padx=5)
    
    def load_categories(self):
        # 清空现有数据
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # 加载分类数据
        categories = CategoryService.get_all_categories()
        
        for category in categories:
            description = category.description if category.description else ""
            self.tree.insert("", tk.END, values=(
                category.id,
                category.name,
                description
            ))
        
        # 斑马纹效果
        for i, item_id in enumerate(self.tree.get_children()):
            if i % 2 == 1:
                self.tree.item(item_id, tags=('oddrow',))
        
        self.tree.tag_configure('oddrow', background='#f8f8f8')
    
    def on_select(self, event):
        pass
    
    def get_selected_category(self):
        selected = self.tree.selection()
        if not selected:
            return None
        
        item_values = self.tree.item(selected[0])['values']
        category_id = item_values[0]
        
        return CategoryService.get_category_by_id(category_id)
    
    def open_add_form(self):
        CategoryEditDialog(self.window, "添加分类", None, self.load_categories)
    
    def open_edit_form(self):
        category = self.get_selected_category()
        if not category:
            messagebox.showwarning("提示", "请先选择要编辑的分类")
            return
        
        CategoryEditDialog(self.window, "编辑分类", category, self.load_categories)
    
    def delete_category(self):
        category = self.get_selected_category()
        if not category:
            messagebox.showwarning("提示", "请先选择要删除的分类")
            return
        
        # 不允许删除"未分类"
        if category.name == "未分类":
            messagebox.showwarning("提示", "默认分类 \"未分类\" 不能删除")
            return
        
        confirm = messagebox.askyesno("确认删除", 
                                       f"确定要删除分类 \"{category.name}\" 吗？\n\n注意：只有没有物品使用的分类才能被删除。")
        if confirm:
            if CategoryService.delete_category(category.id):
                messagebox.showinfo("成功", "分类删除成功")
                self.load_categories()
                if self.refresh_callback:
                    self.refresh_callback()
            else:
                messagebox.showerror("错误", "删除失败。可能是该分类下还有物品，或者分类不存在。")

class CategoryEditDialog:
    def __init__(self, parent, title, category, refresh_callback):
        self.parent = parent
        self.category = category
        self.refresh_callback = refresh_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title(title)
        self.window.geometry("400x250")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_ui()
    
    def create_ui(self):
        style = ttk.Style()
        style.configure('Form.TLabel', font=('Microsoft YaHei UI', 10))
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=8)
        
        form_frame = ttk.Frame(self.window, padding="30 20 30 20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_text = "添加新分类" if not self.category else "编辑分类"
        ttk.Label(form_frame, text=title_text, 
                 font=('Microsoft YaHei UI', 14, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # 分类名称
        ttk.Label(form_frame, text="分类名称:", style='Form.TLabel').grid(row=1, column=0, sticky=tk.W, pady=10)
        self.name_var = tk.StringVar(value=self.category.name if self.category else "")
        name_entry = ttk.Entry(form_frame, textvariable=self.name_var, width=30)
        name_entry.grid(row=1, column=1, pady=10, sticky=tk.EW)
        name_entry.focus_set()
        
        # 描述
        ttk.Label(form_frame, text="描述:", style='Form.TLabel').grid(row=2, column=0, sticky=tk.W, pady=10)
        self.desc_var = tk.StringVar(value=self.category.description if self.category and self.category.description else "")
        ttk.Entry(form_frame, textvariable=self.desc_var, width=30).grid(row=2, column=1, pady=10, sticky=tk.EW)
        
        # 按钮
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="保存", command=self.save, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="取消", command=self.window.destroy, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        
        # 配置网格
        form_frame.columnconfigure(1, weight=1)
    
    def save(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入分类名称")
            return
        
        category_data = {
            'name': name,
            'description': self.desc_var.get().strip()
        }
        
        try:
            if self.category:
                # 编辑模式
                if CategoryService.update_category(self.category.id, category_data):
                    messagebox.showinfo("成功", "分类更新成功")
                    if self.refresh_callback:
                        self.refresh_callback()
                    self.window.destroy()
                else:
                    messagebox.showerror("错误", "更新失败，请稍后重试")
            else:
                # 添加模式
                CategoryService.add_category(category_data)
                messagebox.showinfo("成功", "分类添加成功")
                if self.refresh_callback:
                    self.refresh_callback()
                self.window.destroy()
        except Exception as e:
            if "UNIQUE constraint failed" in str(e) or "unique" in str(e).lower():
                messagebox.showerror("错误", "分类名称已存在，请使用其他名称")
            else:
                messagebox.showerror("错误", f"操作失败: {str(e)}")
