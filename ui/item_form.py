import tkinter as tk
from tkinter import ttk, messagebox
from services.inventory_service import InventoryService
from services.category_service import CategoryService

class ItemForm:
    def __init__(self, parent, refresh_callback=None):
        self.parent = parent
        self.refresh_callback = refresh_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("添加物品")
        self.window.geometry("450x400")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_form()
    
    def create_form(self):
        # 设置样式
        style = ttk.Style()
        style.configure('Form.TLabel', font=('Microsoft YaHei UI', 10))
        style.configure('Form.TEntry', padding=5)
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=8)
        
        form_frame = ttk.Frame(self.window, padding="30 20 30 20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(form_frame, text="添加新物品", 
                               font=('Microsoft YaHei UI', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky=tk.N)
        
        # 名称
        ttk.Label(form_frame, text="名称:", style='Form.TLabel').grid(row=1, column=0, sticky=tk.W, pady=10)
        self.name_var = tk.StringVar()
        name_entry = ttk.Entry(form_frame, textvariable=self.name_var, width=30)
        name_entry.grid(row=1, column=1, pady=10, sticky=tk.EW)
        name_entry.focus_set()
        
        # 类别 - 使用下拉框
        ttk.Label(form_frame, text="类别:", style='Form.TLabel').grid(row=2, column=0, sticky=tk.W, pady=10)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, 
                                            state='readonly', width=28)
        self.category_combo.grid(row=2, column=1, pady=10, sticky=tk.EW)
        self.load_categories()
        
        # 数量
        ttk.Label(form_frame, text="数量:", style='Form.TLabel').grid(row=3, column=0, sticky=tk.W, pady=10)
        self.quantity_var = tk.IntVar(value=0)
        quantity_spin = ttk.Spinbox(form_frame, from_=0, to=999999, 
                                     textvariable=self.quantity_var, width=28)
        quantity_spin.grid(row=3, column=1, pady=10, sticky=tk.EW)
        
        # 价格
        ttk.Label(form_frame, text="价格:", style='Form.TLabel').grid(row=4, column=0, sticky=tk.W, pady=10)
        self.price_var = tk.DoubleVar(value=0.0)
        price_frame = ttk.Frame(form_frame)
        price_frame.grid(row=4, column=1, pady=10, sticky=tk.EW)
        ttk.Label(price_frame, text="¥", style='Form.TLabel').pack(side=tk.LEFT, padx=(0, 5))
        price_entry = ttk.Entry(price_frame, textvariable=self.price_var, width=25)
        price_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # 位置
        ttk.Label(form_frame, text="位置:", style='Form.TLabel').grid(row=5, column=0, sticky=tk.W, pady=10)
        self.location_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.location_var, width=30).grid(row=5, column=1, pady=10, sticky=tk.EW)
        
        # 按钮
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=30)
        
        ttk.Button(button_frame, text="保存", command=self.save_item, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="取消", command=self.window.destroy, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        
        # 配置网格权重
        form_frame.columnconfigure(1, weight=1)
    
    def load_categories(self):
        categories = CategoryService.get_all_categories()
        category_names = [cat.name for cat in categories]
        self.category_combo['values'] = category_names
        if category_names:
            self.category_combo.current(0)
    
    def save_item(self):
        # 验证输入
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入物品名称")
            return
        
        category_name = self.category_var.get()
        category = CategoryService.get_category_by_name(category_name)
        category_id = category.id if category else None
        
        try:
            quantity = self.quantity_var.get()
            price = self.price_var.get()
        except tk.TclError:
            messagebox.showwarning("提示", "请输入有效的数字")
            return
        
        if quantity < 0:
            messagebox.showwarning("提示", "数量不能为负数")
            return
        
        if price < 0:
            messagebox.showwarning("提示", "价格不能为负数")
            return
        
        item_data = {
            'name': name,
            'category_id': category_id,
            'quantity': quantity,
            'price': price,
            'location': self.location_var.get().strip()
        }
        
        try:
            InventoryService.add_item(item_data)
            messagebox.showinfo("成功", "物品添加成功")
            
            if self.refresh_callback:
                self.refresh_callback()
            
            self.window.destroy()
        except Exception as e:
            messagebox.showerror("错误", f"添加失败: {str(e)}")

class ItemEditForm:
    def __init__(self, parent, item_id, refresh_callback=None):
        self.parent = parent
        self.item_id = item_id
        self.refresh_callback = refresh_callback
        
        # 获取物品信息
        self.item = InventoryService.get_item_by_id(item_id)
        
        if not self.item:
            messagebox.showerror("错误", "未找到该物品")
            return
        
        self.window = tk.Toplevel(parent)
        self.window.title("编辑物品")
        self.window.geometry("450x400")
        self.window.transient(parent)
        self.window.grab_set()
        
        self.create_form()
    
    def create_form(self):
        style = ttk.Style()
        style.configure('Form.TLabel', font=('Microsoft YaHei UI', 10))
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=8)
        
        form_frame = ttk.Frame(self.window, padding="30 20 30 20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title_label = ttk.Label(form_frame, text="编辑物品", 
                               font=('Microsoft YaHei UI', 14, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20), sticky=tk.N)
        
        # 名称
        ttk.Label(form_frame, text="名称:", style='Form.TLabel').grid(row=1, column=0, sticky=tk.W, pady=10)
        self.name_var = tk.StringVar(value=self.item['name'])
        name_entry = ttk.Entry(form_frame, textvariable=self.name_var, width=30)
        name_entry.grid(row=1, column=1, pady=10, sticky=tk.EW)
        name_entry.focus_set()
        
        # 类别
        ttk.Label(form_frame, text="类别:", style='Form.TLabel').grid(row=2, column=0, sticky=tk.W, pady=10)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, 
                                            state='readonly', width=28)
        self.category_combo.grid(row=2, column=1, pady=10, sticky=tk.EW)
        self.load_categories()
        
        # 数量
        ttk.Label(form_frame, text="数量:", style='Form.TLabel').grid(row=3, column=0, sticky=tk.W, pady=10)
        self.quantity_var = tk.IntVar(value=self.item['quantity'])
        quantity_spin = ttk.Spinbox(form_frame, from_=0, to=999999, 
                                     textvariable=self.quantity_var, width=28)
        quantity_spin.grid(row=3, column=1, pady=10, sticky=tk.EW)
        
        # 价格
        ttk.Label(form_frame, text="价格:", style='Form.TLabel').grid(row=4, column=0, sticky=tk.W, pady=10)
        self.price_var = tk.DoubleVar(value=self.item['price'])
        price_frame = ttk.Frame(form_frame)
        price_frame.grid(row=4, column=1, pady=10, sticky=tk.EW)
        ttk.Label(price_frame, text="¥", style='Form.TLabel').pack(side=tk.LEFT, padx=(0, 5))
        price_entry = ttk.Entry(price_frame, textvariable=self.price_var, width=25)
        price_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # 位置
        ttk.Label(form_frame, text="位置:", style='Form.TLabel').grid(row=5, column=0, sticky=tk.W, pady=10)
        self.location_var = tk.StringVar(value=self.item['location'])
        ttk.Entry(form_frame, textvariable=self.location_var, width=30).grid(row=5, column=1, pady=10, sticky=tk.EW)
        
        # 按钮
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=30)
        
        ttk.Button(button_frame, text="保存", command=self.save_item, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="取消", command=self.window.destroy, 
                  style='Action.TButton').pack(side=tk.LEFT, padx=10)
        
        # 配置网格权重
        form_frame.columnconfigure(1, weight=1)
    
    def load_categories(self):
        categories = CategoryService.get_all_categories()
        category_names = [cat.name for cat in categories]
        self.category_combo['values'] = category_names
        
        # 设置当前分类
        if self.item.get('category_name') and self.item['category_name'] in category_names:
            self.category_combo.set(self.item['category_name'])
        elif category_names:
            self.category_combo.current(0)
    
    def save_item(self):
        # 验证输入
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入物品名称")
            return
        
        category_name = self.category_var.get()
        category = CategoryService.get_category_by_name(category_name)
        category_id = category.id if category else None
        
        try:
            quantity = self.quantity_var.get()
            price = self.price_var.get()
        except tk.TclError:
            messagebox.showwarning("提示", "请输入有效的数字")
            return
        
        if quantity < 0:
            messagebox.showwarning("提示", "数量不能为负数")
            return
        
        if price < 0:
            messagebox.showwarning("提示", "价格不能为负数")
            return
        
        item_data = {
            'name': name,
            'category_id': category_id,
            'quantity': quantity,
            'price': price,
            'location': self.location_var.get().strip()
        }
        
        try:
            if InventoryService.update_item(self.item_id, item_data):
                messagebox.showinfo("成功", "物品更新成功")
                
                if self.refresh_callback:
                    self.refresh_callback()
                
                self.window.destroy()
            else:
                messagebox.showerror("错误", "更新失败，请稍后重试")
        except Exception as e:
            messagebox.showerror("错误", f"更新失败: {str(e)}")
