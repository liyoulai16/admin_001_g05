def validate_item_data(item_data):
    errors = []
    
    if not item_data.get('name'):
        errors.append('名称不能为空')
    
    if not item_data.get('category'):
        errors.append('类别不能为空')
    
    try:
        quantity = int(item_data.get('quantity', 0))
        if quantity < 0:
            errors.append('数量不能为负数')
    except ValueError:
        errors.append('数量必须是整数')
    
    try:
        price = float(item_data.get('price', 0))
        if price < 0:
            errors.append('价格不能为负数')
    except ValueError:
        errors.append('价格必须是数字')
    
    if not item_data.get('location'):
        errors.append('位置不能为空')
    
    return errors

def validate_user_data(user_data):
    errors = []
    
    if not user_data.get('username'):
        errors.append('用户名不能为空')
    
    if not user_data.get('role'):
        errors.append('角色不能为空')
    
    if user_data.get('role') not in ['admin', 'user']:
        errors.append('角色必须是admin或user')
    
    return errors
