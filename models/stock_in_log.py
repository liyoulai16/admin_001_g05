class StockInLog:
    def __init__(self, id, item_id, quantity, previous_quantity, new_quantity,
                 operator_id=None, operator_name=None, remark=None, created_at=None):
        self.id = id
        self.item_id = item_id
        self.quantity = quantity
        self.previous_quantity = previous_quantity
        self.new_quantity = new_quantity
        self.operator_id = operator_id
        self.operator_name = operator_name
        self.remark = remark
        self.created_at = created_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'item_id': self.item_id,
            'quantity': self.quantity,
            'previous_quantity': self.previous_quantity,
            'new_quantity': self.new_quantity,
            'operator_id': self.operator_id,
            'operator_name': self.operator_name,
            'remark': self.remark,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data['id'],
            data['item_id'],
            data['quantity'],
            data['previous_quantity'],
            data['new_quantity'],
            data.get('operator_id'),
            data.get('operator_name'),
            data.get('remark'),
            data.get('created_at')
        )
