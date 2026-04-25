class ThemeManager:
    _instance = None
    _current_theme = 'light'
    _callbacks = []
    
    LIGHT_THEME = {
        'bg': '#f8f9fa',
        'bg_secondary': '#ffffff',
        'bg_tertiary': '#ecf0f1',
        'fg': '#2c3e50',
        'fg_secondary': '#555555',
        'fg_muted': '#7f8c8d',
        'accent': '#3498db',
        'accent_hover': '#2980b9',
        'success': '#27ae60',
        'warning': '#f39c12',
        'danger': '#e74c3c',
        'purple': '#9b59b6',
        'teal': '#1abc9c',
        'dark': '#34495e',
        'border': '#bdc3c7',
        'border_light': '#e0e0e0',
        'input_bg': '#ecf0f1',
        'input_fg': '#2c3e50',
        'tree_bg': '#ffffff',
        'tree_fg': '#000000',
        'tree_heading_bg': '#3498db',
        'tree_heading_fg': '#ffffff',
        'tree_selected_bg': '#2980b9',
        'tree_selected_fg': '#ffffff',
        'tree_oddrow': '#f8f9fa',
        'tree_evenrow': '#ffffff',
        'low_stock': '#fff3cd',
        'card_bg': '#ffffff',
        'card_border': '#dee2e6',
        'status_bar': '#ecf0f1',
        'toolbar': '#ecf0f1',
        'filter_bar': '#f8f9fa',
    }
    
    DARK_THEME = {
        'bg': '#1a1a2e',
        'bg_secondary': '#16213e',
        'bg_tertiary': '#0f3460',
        'fg': '#e8e8e8',
        'fg_secondary': '#b0b0b0',
        'fg_muted': '#888888',
        'accent': '#e94560',
        'accent_hover': '#ff6b6b',
        'success': '#00d68f',
        'warning': '#ffaa00',
        'danger': '#ff3b30',
        'purple': '#bf5af2',
        'teal': '#5ac8fa',
        'dark': '#1c1c1e',
        'border': '#3a3a3c',
        'border_light': '#2c2c2e',
        'input_bg': '#2c2c2e',
        'input_fg': '#e8e8e8',
        'tree_bg': '#1c1c1e',
        'tree_fg': '#e8e8e8',
        'tree_heading_bg': '#e94560',
        'tree_heading_fg': '#ffffff',
        'tree_selected_bg': '#ff6b6b',
        'tree_selected_fg': '#ffffff',
        'tree_oddrow': '#2c2c2e',
        'tree_evenrow': '#1c1c1e',
        'low_stock': '#3a2e2e',
        'card_bg': '#1c1c1e',
        'card_border': '#3a3a3c',
        'status_bar': '#16213e',
        'toolbar': '#16213e',
        'filter_bar': '#1a1a2e',
    }
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    @classmethod
    def get_theme(cls):
        return cls.LIGHT_THEME if cls._current_theme == 'light' else cls.DARK_THEME
    
    @classmethod
    def get_current_theme_name(cls):
        return cls._current_theme
    
    @classmethod
    def set_theme(cls, theme_name):
        if theme_name in ['light', 'dark']:
            cls._current_theme = theme_name
            cls._notify_callbacks()
    
    @classmethod
    def toggle_theme(cls):
        cls._current_theme = 'dark' if cls._current_theme == 'light' else 'light'
        cls._notify_callbacks()
    
    @classmethod
    def register_callback(cls, callback):
        if callback not in cls._callbacks:
            cls._callbacks.append(callback)
    
    @classmethod
    def unregister_callback(cls, callback):
        if callback in cls._callbacks:
            cls._callbacks.remove(callback)
    
    @classmethod
    def _notify_callbacks(cls):
        for callback in cls._callbacks:
            try:
                callback()
            except:
                pass
    
    @classmethod
    def is_dark(cls):
        return cls._current_theme == 'dark'
    
    @classmethod
    def is_light(cls):
        return cls._current_theme == 'light'
    
    @classmethod
    def get(cls, key, default=None):
        theme = cls.get_theme()
        return theme.get(key, default)

theme_manager = ThemeManager()
