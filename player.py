from colorama import Fore
from inflect import engine

_inflect = engine()

class Player:
    def __init__(self, name='', house='',position=(2,2),inventory=[],strength='',weakness=''):
        self.name = name
        self.icon = '🧍'
        self.strength= strength
        self.weakness= weakness
        self.house = house
        self.inventory = inventory
        self.position = position
        
    def __str__(self):
        num_items = len(self.inventory)
        collection = ''
        if num_items==0:
            collection = f'{_inflect.number_to_words(num_items)} {_inflect.plural_noun('item',num_items)}'
        else: 
            collection=', '.join(self.inventory)
        return f'''
    Avatar: {self.icon}
    Name: {self.name}
    Club: {self.house}
    Strength: {self.strength}
    Weakness: {self.weakness}
    Collections: {collection}
    '''
    
    def move_up(self):
        return (-1,0)
    
    def move_down(self):
        return (1,0)
    
    def move_left(self):
        return (0,-1)
    
    def move_right(self):
        return (0,1)
    
            
    """ def move_up(self,size):
        row = self.position[0]-1
        if row in range(size):
            self.position=(row,self.position[1]) """
        
        