class Item:
    def __init__(self, id, name, category_id, location_id, quantity, price):
        self.id = id
        self.name = name
        self.category_id = category_id
        self.location_id = location_id
        self.quantity = quantity
        self.price = price
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category_id': self.category_id,
            'location_id': self.location_id,
            'quantity': self.quantity,
            'price': self.price
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data['id'],
            data['name'],
            data['category_id'],
            data['location_id'],
            data['quantity'],
            data['price']
        )
