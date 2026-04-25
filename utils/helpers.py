def format_currency(amount):
    return f"¥{amount:.2f}"

def format_date(date_string):
    # 假设日期格式为 YYYY-MM-DD HH:MM:SS
    if not date_string:
        return ""
    
    # 简单的日期格式化
    return date_string

def get_category_options():
    return [
        "电子产品",
        "办公用品",
        "家具",
        "设备",
        "其他"
    ]

def get_location_options():
    return [
        "仓库A",
        "仓库B",
        "办公室",
        "展厅",
        "其他"
    ]
