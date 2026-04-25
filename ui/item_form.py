import tkinter as tk
from tkinter import ttk, messagebox
from services.inventory_service import InventoryService
from services.category_service import CategoryService
from services.location_service import LocationService

class ItemForm:
    def __init__(self, parent, refresh_callback=None):
        self.parent = parent
        self.refresh_callback = refresh_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("添加物品")
        self.window.geometry("500x480")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.resizable(False, False)
        
        self.setup_styles()
        self.create_form()
    
    def setup_styles(self):
        style = ttk.Style()
        style.configure('Form.TLabel', font=('Microsoft YaHei UI', 10))
        style.configure('Form.TEntry', padding=5)
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=10)
    
    def create_form(self):
        main_frame = tk.Frame(self.window, bg='#ffffff')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(main_frame, bg='#3498db', pady=15)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="➕ 添加新物品",
                 font=('Microsoft YaHei UI', 16, 'bold'),
                 bg='#3498db', fg='white').pack()
        
        form_frame = tk.Frame(main_frame, bg='#ffffff', padx=40, pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        self.create_form_fields(form_frame)
        
        button_frame = tk.Frame(main_frame, bg='#f8f9fa', pady=15)
        button_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Button(button_frame, text="💾 保存",
                  command=self.save_item,
                  font=('Microsoft YaHei UI', 11, 'bold'),
                  bg='#3498db', fg='white',
                  activebackground='#2980b9', activeforeground='white',
                  relief=tk.FLAT, padx=30, pady=8,
                  cursor='hand2').pack(side=tk.LEFT, padx=(40, 10))
        
        tk.Button(button_frame, text="❌ 取消",
                  command=self.window.destroy,
                  font=('Microsoft YaHei UI', 11),
                  bg='#95a5a6', fg='white',
                  activebackground='#7f8c8d', activeforeground='white',
                  relief=tk.FLAT, padx=30, pady=8,
                  cursor='hand2').pack(side=tk.LEFT, padx=10)
    
    def create_form_fields(self, parent):
        row = 0
        
        tk.Label(parent, text="物品名称:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.name_var = tk.StringVar()
        name_frame = tk.Frame(parent, bg='#ffffff')
        name_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        name_entry = ttk.Entry(name_frame, textvariable=self.name_var, width=30, font=('Microsoft YaHei UI', 10))
        name_entry.pack(fill=tk.X)
        name_entry.focus_set()
        row += 1
        
        tk.Label(parent, text="物品类别:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(parent, textvariable=self.category_var,
                                            state='readonly', width=28, font=('Microsoft YaHei UI', 10))
        self.category_combo.grid(row=row, column=1, pady=10, sticky=tk.EW)
        self.load_categories()
        row += 1
        
        tk.Label(parent, text="存放位置:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.location_var = tk.StringVar()
        self.location_combo = ttk.Combobox(parent, textvariable=self.location_var,
                                            state='readonly', width=28, font=('Microsoft YaHei UI', 10))
        self.location_combo.grid(row=row, column=1, pady=10, sticky=tk.EW)
        self.load_locations()
        row += 1
        
        tk.Label(parent, text="库存数量:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.quantity_var = tk.IntVar(value=0)
        quantity_frame = tk.Frame(parent, bg='#ffffff')
        quantity_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        ttk.Spinbox(quantity_frame, from_=0, to=999999,
                    textvariable=self.quantity_var, width=28, font=('Microsoft YaHei UI', 10)).pack(fill=tk.X)
        row += 1
        
        tk.Label(parent, text="物品价格:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.price_var = tk.DoubleVar(value=0.0)
        price_frame = tk.Frame(parent, bg='#ffffff')
        price_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        price_entry = ttk.Entry(price_frame, textvariable=self.price_var, width=25, font=('Microsoft YaHei UI', 10))
        price_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Label(price_frame, text="¥", font=('Microsoft YaHei UI', 12, 'bold'),
                 bg='#ffffff', fg='#e74c3c').pack(side=tk.LEFT, padx=(5, 0))
        row += 1
        
        parent.columnconfigure(1, weight=1)
    
    def load_categories(self):
        categories = CategoryService.get_all_categories()
        category_names = [cat.name for cat in categories]
        self.category_combo['values'] = category_names
        if category_names:
            self.category_combo.current(0)
    
    def load_locations(self):
        locations = LocationService.get_all_locations()
        location_names = [loc.name for loc in locations]
        self.location_combo['values'] = location_names
        if location_names:
            self.location_combo.current(0)
    
    def save_item(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入物品名称")
            return
        
        category_name = self.category_var.get()
        category = CategoryService.get_category_by_name(category_name)
        category_id = category.id if category else None
        
        location_name = self.location_var.get()
        location = LocationService.get_location_by_name(location_name)
        location_id = location.id if location else None
        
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
            'location_id': location_id,
            'quantity': quantity,
            'price': price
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
        
        self.item = InventoryService.get_item_by_id(item_id)
        
        if not self.item:
            messagebox.showerror("错误", "未找到该物品")
            return
        
        self.window = tk.Toplevel(parent)
        self.window.title("编辑物品")
        self.window.geometry("500x480")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.resizable(False, False)
        
        self.setup_styles()
        self.create_form()
    
    def setup_styles(self):
        style = ttk.Style()
        style.configure('Form.TLabel', font=('Microsoft YaHei UI', 10))
        style.configure('Action.TButton', font=('Microsoft YaHei UI', 10), padding=10)
    
    def create_form(self):
        main_frame = tk.Frame(self.window, bg='#ffffff')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(main_frame, bg='#f39c12', pady=15)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="✏️ 编辑物品",
                 font=('Microsoft YaHei UI', 16, 'bold'),
                 bg='#f39c12', fg='white').pack()
        
        form_frame = tk.Frame(main_frame, bg='#ffffff', padx=40, pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        self.create_form_fields(form_frame)
        
        button_frame = tk.Frame(main_frame, bg='#f8f9fa', pady=15)
        button_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Button(button_frame, text="💾 保存",
                  command=self.save_item,
                  font=('Microsoft YaHei UI', 11, 'bold'),
                  bg='#3498db', fg='white',
                  activebackground='#2980b9', activeforeground='white',
                  relief=tk.FLAT, padx=30, pady=8,
                  cursor='hand2').pack(side=tk.LEFT, padx=(40, 10))
        
        tk.Button(button_frame, text="❌ 取消",
                  command=self.window.destroy,
                  font=('Microsoft YaHei UI', 11),
                  bg='#95a5a6', fg='white',
                  activebackground='#7f8c8d', activeforeground='white',
                  relief=tk.FLAT, padx=30, pady=8,
                  cursor='hand2').pack(side=tk.LEFT, padx=10)
    
    def create_form_fields(self, parent):
        row = 0
        
        tk.Label(parent, text="物品名称:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.name_var = tk.StringVar(value=self.item['name'])
        name_frame = tk.Frame(parent, bg='#ffffff')
        name_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        name_entry = ttk.Entry(name_frame, textvariable=self.name_var, width=30, font=('Microsoft YaHei UI', 10))
        name_entry.pack(fill=tk.X)
        name_entry.focus_set()
        row += 1
        
        tk.Label(parent, text="物品类别:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(parent, textvariable=self.category_var,
                                            state='readonly', width=28, font=('Microsoft YaHei UI', 10))
        self.category_combo.grid(row=row, column=1, pady=10, sticky=tk.EW)
        self.load_categories()
        row += 1
        
        tk.Label(parent, text="存放位置:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.location_var = tk.StringVar()
        self.location_combo = ttk.Combobox(parent, textvariable=self.location_var,
                                            state='readonly', width=28, font=('Microsoft YaHei UI', 10))
        self.location_combo.grid(row=row, column=1, pady=10, sticky=tk.EW)
        self.load_locations()
        row += 1
        
        tk.Label(parent, text="库存数量:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.quantity_var = tk.IntVar(value=self.item['quantity'])
        quantity_frame = tk.Frame(parent, bg='#ffffff')
        quantity_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        ttk.Spinbox(quantity_frame, from_=0, to=999999,
                    textvariable=self.quantity_var, width=28, font=('Microsoft YaHei UI', 10)).pack(fill=tk.X)
        row += 1
        
        tk.Label(parent, text="物品价格:",
                 font=('Microsoft YaHei UI', 10),
                 bg='#ffffff', fg='#333333').grid(row=row, column=0, sticky=tk.W, pady=10)
        self.price_var = tk.DoubleVar(value=self.item['price'])
        price_frame = tk.Frame(parent, bg='#ffffff')
        price_frame.grid(row=row, column=1, pady=10, sticky=tk.EW)
        price_entry = ttk.Entry(price_frame, textvariable=self.price_var, width=25, font=('Microsoft YaHei UI', 10))
        price_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Label(price_frame, text="¥", font=('Microsoft YaHei UI', 12, 'bold'),
                 bg='#ffffff', fg='#e74c3c').pack(side=tk.LEFT, padx=(5, 0))
        row += 1
        
        parent.columnconfigure(1, weight=1)
    
    def load_categories(self):
        categories = CategoryService.get_all_categories()
        category_names = [cat.name for cat in categories]
        self.category_combo['values'] = category_names
        
        if self.item.get('category_name') and self.item['category_name'] in category_names:
            self.category_combo.set(self.item['category_name'])
        elif category_names:
            self.category_combo.current(0)
    
    def load_locations(self):
        locations = LocationService.get_all_locations()
        location_names = [loc.name for loc in locations]
        self.location_combo['values'] = location_names
        
        if self.item.get('location_name') and self.item['location_name'] in location_names:
            self.location_combo.set(self.item['location_name'])
        elif location_names:
            self.location_combo.current(0)
    
    def save_item(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入物品名称")
            return
        
        category_name = self.category_var.get()
        category = CategoryService.get_category_by_name(category_name)
        category_id = category.id if category else None
        
        location_name = self.location_var.get()
        location = LocationService.get_location_by_name(location_name)
        location_id = location.id if location else None
        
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
            'location_id': location_id,
            'quantity': quantity,
            'price': price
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
