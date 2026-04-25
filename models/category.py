class Category:
    def __init__(self, id, name, description=None, created_at=None):
        self.id = id
        self.name = name
        self.description = description
        self.created_at = created_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data['id'],
            data['name'],
            data.get('description'),
            data.get('created_at')
        )
