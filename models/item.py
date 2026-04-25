class Item:
    def __init__(self, id, name, category_id, quantity, price, location):
        self.id = id
        self.name = name
        self.category_id = category_id
        self.quantity = quantity
        self.price = price
        self.location = location
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category_id': self.category_id,
            'quantity': self.quantity,
            'price': self.price,
            'location': self.location
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data['id'],
            data['name'],
            data['category_id'],
            data['quantity'],
            data['price'],
            data['location']
        )
