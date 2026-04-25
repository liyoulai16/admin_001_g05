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
        'bg': '#2d3748',
        'bg_secondary': '#1a202c',
        'bg_tertiary': '#4a5568',
        'fg': '#e2e8f0',
        'fg_secondary': '#cbd5e0',
        'fg_muted': '#a0aec0',
        'accent': '#63b3ed',
        'accent_hover': '#4299e1',
        'success': '#68d391',
        'warning': '#f6ad55',
        'danger': '#fc8181',
        'purple': '#b794f4',
        'teal': '#4fd1c5',
        'dark': '#1a202c',
        'border': '#4a5568',
        'border_light': '#2d3748',
        'input_bg': '#4a5568',
        'input_fg': '#e2e8f0',
        'tree_bg': '#1a202c',
        'tree_fg': '#e2e8f0',
        'tree_heading_bg': '#63b3ed',
        'tree_heading_fg': '#ffffff',
        'tree_selected_bg': '#4299e1',
        'tree_selected_fg': '#ffffff',
        'tree_oddrow': '#2d3748',
        'tree_evenrow': '#1a202c',
        'low_stock': '#553c3c',
        'card_bg': '#1a202c',
        'card_border': '#4a5568',
        'status_bar': '#1a202c',
        'toolbar': '#1a202c',
        'filter_bar': '#2d3748',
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
