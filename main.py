import tkinter as tk
from models.database import init_db
from ui.login_window import LoginWindow
from ui.main_window import MainWindow

def create_login_window():
    root = tk.Tk()
    root.title("库存管理系统 - 登录")
    
    def on_login_success(user):
        root.destroy()
        create_main_window(user)
    
    app = LoginWindow(root, on_login_success)
    root.mainloop()

def create_main_window(current_user=None):
    root = tk.Tk()
    app = MainWindow(root, current_user)
    root.mainloop()

if __name__ == "__main__":
    init_db()
    create_login_window()
