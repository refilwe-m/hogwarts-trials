from item import Item


class Room():
    def __init__(self,name='library',description='',exits=[],items=[]):
        self.items = items
        self.name = name
        self.exits = exits
        self.description = description  
    
            
    def __str__(self):
        #TODO: User Console Markdowns for readability and update view of exits
        return f"""
        ROOM INFO:
        📍 {self.description}
        🚪 Exits: {self.exits}
        🔭 Items: {self.items_str()}
    """
    
    def items_str(self):
        _items = ''
        for item in self.items:
            _items+=f'{item['icon']}:{item['name']}\n'
        return _items
    
    def connect_items_to_room(self):
        pass    
                
    