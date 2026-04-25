import tkinter as tk
from models.database import init_db
from ui.main_window import MainWindow

if __name__ == "__main__":
    # 初始化数据库
    init_db()
    
    # 创建主窗口
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()
