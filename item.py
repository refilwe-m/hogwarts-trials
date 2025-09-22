class Item:
    def __init__(self,name,icon,position):
        self.name = name
        self.icon=icon
        self.position=position
    
    
    def detailed_items(self):
        _items = []
        for item in self.room['items']:
            _items.append(self.items[item])
        return _items
    
    def items_str(self):
        _items = """"""
        for item in self.room['items']:
            _items+=f'- {self.items[item]}\n'
        return _items