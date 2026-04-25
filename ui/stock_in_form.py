import tkinter as tk
from tkinter import ttk, messagebox
from services.stock_in_service import StockInService
from services.inventory_service import InventoryService
from utils.theme_manager import theme_manager

class StockInForm:
    def __init__(self, parent, item_id=None, item_name=None, current_user=None, refresh_callback=None):
        self.parent = parent
        self.item_id = item_id
        self.current_user = current_user
        self.refresh_callback = refresh_callback
        
        self.window = tk.Toplevel(parent)
        self.window.title("物品入库")
        self.window.geometry("480x480")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()
        
        self.theme = theme_manager.get_theme()
        self.setup_styles()
        self.create_ui()
        
        if item_name:
            self.item_name_var.set(item_name)
    
    def setup_styles(self):
        style = ttk.Style()
        
        style.configure('StockIn.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground=self.theme['fg'])
        
        style.configure('StockIn.Title.TLabel',
                       font=('Microsoft YaHei UI', 14, 'bold'),
                       foreground=self.theme['accent'])
        
        style.configure('StockIn.TButton',
                       font=('Microsoft YaHei UI', 11, 'bold'),
                       padding=10)
        
        style.configure('StockIn.TEntry',
                       padding=8,
                       font=('Microsoft YaHei UI', 10))
    
    def create_ui(self):
        main_frame = tk.Frame(self.window, bg=self.theme['bg_secondary'])
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        header_frame = tk.Frame(main_frame, bg=self.theme['accent'], pady=15)
        header_frame.pack(fill=tk.X)
        
        tk.Label(header_frame, text="📥 物品入库",
                 font=('Microsoft YaHei UI', 16, 'bold'),
                 bg=self.theme['accent'], fg='white').pack()
        
        content_frame = tk.Frame(main_frame, bg=self.theme['bg_secondary'], padx=40, pady=35)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(content_frame, text="物品名称",
                 font=('Microsoft YaHei UI', 10, 'bold'),
                 bg=self.theme['bg_secondary'], fg=self.theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        self.item_name_var = tk.StringVar()
        item_container = tk.Frame(content_frame, bg=self.theme['input_bg'], relief=tk.SOLID, bd=1)
        item_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(item_container, text="📦", font=('Segoe UI Emoji', 14),
                 bg=self.theme['input_bg'], fg=self.theme['accent']).pack(side=tk.LEFT, padx=(12, 8), pady=10)
        
        item_entry = tk.Entry(item_container, textvariable=self.item_name_var,
                               font=('Microsoft YaHei UI', 10),
                               bg=self.theme['input_bg'], fg=self.theme['input_fg'],
                               relief=tk.FLAT, state='readonly')
        item_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=10)
        
        tk.Label(content_frame, text="入库数量",
                 font=('Microsoft YaHei UI', 10, 'bold'),
                 bg=self.theme['bg_secondary'], fg=self.theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        self.quantity_var = tk.IntVar(value=1)
        qty_container = tk.Frame(content_frame, bg=self.theme['input_bg'], relief=tk.SOLID, bd=1)
        qty_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(qty_container, text="➕", font=('Segoe UI Emoji', 14),
                 bg=self.theme['input_bg'], fg=self.theme['success']).pack(side=tk.LEFT, padx=(12, 8), pady=10)
        
        qty_spin = tk.Spinbox(qty_container, from_=1, to=999999,
                              textvariable=self.quantity_var,
                              font=('Microsoft YaHei UI', 12, 'bold'),
                              bg=self.theme['input_bg'], fg=self.theme['input_fg'],
                              relief=tk.FLAT, buttonbackground=self.theme['accent'])
        qty_spin.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=10)
        
        tk.Label(content_frame, text="备注（可选）",
                 font=('Microsoft YaHei UI', 10, 'bold'),
                 bg=self.theme['bg_secondary'], fg=self.theme['fg']).pack(anchor=tk.W, pady=(0, 8))
        
        self.remark_var = tk.StringVar()
        remark_container = tk.Frame(content_frame, bg=self.theme['input_bg'], relief=tk.SOLID, bd=1)
        remark_container.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(remark_container, text="📝", font=('Segoe UI Emoji', 14),
                 bg=self.theme['input_bg'], fg=self.theme['warning']).pack(side=tk.LEFT, padx=(12, 8), pady=10)
        
        remark_entry = tk.Entry(remark_container, textvariable=self.remark_var,
                                font=('Microsoft YaHei UI', 10),
                                bg=self.theme['input_bg'], fg=self.theme['input_fg'],
                                relief=tk.FLAT)
        remark_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12), pady=10)
        
        button_frame = tk.Frame(content_frame, bg=self.theme['bg_secondary'])
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        confirm_btn = tk.Button(button_frame, text="✅ 确认入库",
                                font=('Microsoft YaHei UI', 12, 'bold'),
                                bg=self.theme['success'], fg='white',
                                activebackground='#219a52', activeforeground='white',
                                relief=tk.FLAT, cursor='hand2',
                                command=self.do_stock_in,
                                padx=20, pady=16, height=1)
        confirm_btn.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        
        cancel_btn = tk.Button(button_frame, text="❌ 取消",
                               font=('Microsoft YaHei UI', 11),
                               bg=self.theme['dark'], fg='white',
                               activebackground='#2c3e50', activeforeground='white',
                               relief=tk.FLAT, cursor='hand2',
                               command=self.window.destroy,
                               padx=20, pady=16, height=1)
        cancel_btn.pack(side=tk.RIGHT, padx=(10, 0), fill=tk.X, expand=True)
        
        qty_spin.focus_set()
    
    def do_stock_in(self):
        if not self.item_id:
            messagebox.showwarning("提示", "请先选择要入库的物品", parent=self.window)
            return
        
        try:
            quantity = self.quantity_var.get()
        except tk.TclError:
            messagebox.showwarning("提示", "请输入有效的数量", parent=self.window)
            return
        
        if quantity <= 0:
            messagebox.showwarning("提示", "入库数量必须大于0", parent=self.window)
            return
        
        operator_id = self.current_user.id if self.current_user else None
        operator_name = self.current_user.username if self.current_user else None
        remark = self.remark_var.get().strip() or None
        
        success, message = StockInService.add_stock_in(
            self.item_id, quantity, operator_id, operator_name, remark
        )
        
        if success:
            messagebox.showinfo("成功", message, parent=self.window)
            if self.refresh_callback:
                self.refresh_callback()
            self.window.destroy()
        else:
            messagebox.showerror("失败", message, parent=self.window)

class StockInLogViewer:
    def __init__(self, parent, item_id=None):
        self.parent = parent
        self.item_id = item_id
        
        self.window = tk.Toplevel(parent)
        self.window.title("入库记录")
        self.window.geometry("900x600")
        self.window.minsize(700, 500)
        self.window.transient(parent)
        
        self.theme = theme_manager.get_theme()
        self.setup_styles()
        self.create_ui()
        self.load_logs()
    
    def setup_styles(self):
        style = ttk.Style()
        
        style.configure('Log.Treeview',
                       background=self.theme['tree_bg'],
                       foreground=self.theme['tree_fg'],
                       rowheight=30,
                       fieldbackground=self.theme['tree_bg'],
                       borderwidth=1,
                       relief='solid')
        
        style.configure('Log.Treeview.Heading',
                       background=self.theme['tree_heading_bg'],
                       foreground=self.theme['tree_heading_fg'],
                       font=('Microsoft YaHei UI', 10, 'bold'),
                       padding=8,
                       relief='flat')
        
        style.map('Log.Treeview',
                 background=[('selected', self.theme['tree_selected_bg'])],
                 foreground=[('selected', self.theme['tree_selected_fg'])])
        
        style.configure('Log.TButton',
                       font=('Microsoft YaHei UI', 10),
                       padding=8)
        
        style.configure('Log.Title.TLabel',
                       font=('Microsoft YaHei UI', 14, 'bold'),
                       foreground=self.theme['fg'])
        
        style.configure('Log.Count.TLabel',
                       font=('Microsoft YaHei UI', 10),
                       foreground=self.theme['fg_muted'])
    
    def create_ui(self):
        main_frame = tk.Frame(self.window, bg=self.theme['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        title_frame = tk.Frame(main_frame, bg=self.theme['bg'])
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_text = f"📋 入库记录 - {self.item_id}" if self.item_id else "📋 全部入库记录"
        tk.Label(title_frame, text=title_text,
                 font=('Microsoft YaHei UI', 14, 'bold'),
                 bg=self.theme['bg'], fg=self.theme['fg']).pack(side=tk.LEFT)
        
        self.log_count_label = tk.Label(title_frame, text="共 0 条记录",
                                         font=('Microsoft YaHei UI', 10),
                                         bg=self.theme['bg'], fg=self.theme['fg_muted'])
        self.log_count_label.pack(side=tk.RIGHT)
        
        tree_container = tk.Frame(main_frame, bg=self.theme['bg_tertiary'], relief=tk.SOLID, bd=1)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ("id", "item_name", "quantity", "prev_qty", "new_qty", "operator", "remark", "time")
        self.tree = ttk.Treeview(tree_container,
                                 columns=columns,
                                 show="headings",
                                 style='Log.Treeview',
                                 selectmode='browse')
        
        self.tree.heading("id", text="ID", anchor=tk.CENTER)
        self.tree.heading("item_name", text="物品名称", anchor=tk.W)
        self.tree.heading("quantity", text="入库数量", anchor=tk.CENTER)
        self.tree.heading("prev_qty", text="原数量", anchor=tk.CENTER)
        self.tree.heading("new_qty", text="新数量", anchor=tk.CENTER)
        self.tree.heading("operator", text="操作人", anchor=tk.W)
        self.tree.heading("remark", text="备注", anchor=tk.W)
        self.tree.heading("time", text="操作时间", anchor=tk.W)
        
        self.tree.column("id", width=50, anchor=tk.CENTER, stretch=False)
        self.tree.column("item_name", width=150, anchor=tk.W, stretch=True)
        self.tree.column("quantity", width=90, anchor=tk.CENTER, stretch=False)
        self.tree.column("prev_qty", width=70, anchor=tk.CENTER, stretch=False)
        self.tree.column("new_qty", width=70, anchor=tk.CENTER, stretch=False)
        self.tree.column("operator", width=100, anchor=tk.W, stretch=False)
        self.tree.column("remark", width=150, anchor=tk.W, stretch=True)
        self.tree.column("time", width=160, anchor=tk.W, stretch=False)
        
        self.tree.pack(fill=tk.BOTH, expand=True, side=tk.LEFT, padx=1, pady=1)
        
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.tree.yview)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(main_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        h_scrollbar.pack(fill=tk.X, pady=(5, 0))
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        self.tree.tag_configure('oddrow', background=self.theme['tree_oddrow'])
        self.tree.tag_configure('evenrow', background=self.theme['tree_evenrow'])
        
        button_frame = tk.Frame(main_frame, bg=self.theme['bg'])
        button_frame.pack(fill=tk.X, pady=(15, 0))
        
        refresh_btn = tk.Button(button_frame, text="🔄 刷新",
                                font=('Microsoft YaHei UI', 10),
                                bg=self.theme['accent'], fg='white',
                                activebackground=self.theme['accent_hover'], activeforeground='white',
                                relief=tk.FLAT, cursor='hand2',
                                command=self.load_logs,
                                padx=15, pady=6)
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = tk.Button(button_frame, text="🗑️ 删除选中",
                              font=('Microsoft YaHei UI', 10),
                              bg=self.theme['danger'], fg='white',
                              activebackground='#e53e3e', activeforeground='white',
                              relief=tk.FLAT, cursor='hand2',
                              command=self.delete_selected_log,
                              padx=15, pady=6)
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = tk.Button(button_frame, text="❌ 关闭",
                              font=('Microsoft YaHei UI', 10),
                              bg=self.theme['dark'], fg='white',
                              activebackground='#2c3e50', activeforeground='white',
                              relief=tk.FLAT, cursor='hand2',
                              command=self.window.destroy,
                              padx=15, pady=6)
        close_btn.pack(side=tk.RIGHT, padx=5)
    
    def load_logs(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if self.item_id:
            logs = StockInService.get_logs_by_item(self.item_id, limit=200)
        else:
            logs = StockInService.get_all_logs(limit=200)
        
        for log in logs:
            operator = log['operator_name'] or "系统"
            remark = log['remark'] or "-"
            
            self.tree.insert("", tk.END, values=(
                log['id'],
                log['item_name'],
                f"+{log['quantity']}",
                log['previous_quantity'],
                log['new_quantity'],
                operator,
                remark,
                log['created_at']
            ))
        
        for i, item_id in enumerate(self.tree.get_children()):
            if i % 2 == 1:
                self.tree.item(item_id, tags=('oddrow',))
            else:
                self.tree.item(item_id, tags=('evenrow',))
        
        self.log_count_label.config(text=f"共 {len(logs)} 条记录")
    
    def delete_selected_log(self):
        selected_items = self.tree.selection()
        
        if not selected_items:
            messagebox.showwarning("提示", "请先选择要删除的入库记录", parent=self.window)
            return
        
        selected_item = selected_items[0]
        values = self.tree.item(selected_item, 'values')
        log_id = values[0]
        item_name = values[1]
        quantity = values[2]
        
        log_details = StockInService.get_log_by_id(log_id)
        
        if not log_details:
            messagebox.showerror("错误", "无法获取入库记录详情", parent=self.window)
            return
        
        confirm_message = f"确定要删除这条入库记录吗？\n\n"
        confirm_message += f"物品名称: {item_name}\n"
        confirm_message += f"入库数量: {quantity}\n"
        confirm_message += f"操作人: {log_details['operator_name'] or '系统'}\n\n"
        confirm_message += "⚠️ 注意：删除此记录将同时回滚库存数量！"
        
        result = messagebox.askyesno("确认删除", confirm_message, parent=self.window)
        
        if result:
            success, message = StockInService.delete_log(log_id)
            
            if success:
                messagebox.showinfo("成功", message, parent=self.window)
                self.load_logs()
            else:
                messagebox.showerror("失败", message, parent=self.window)
