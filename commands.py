from enum import Enum
class Command(Enum):
    UP = "UP"
    DOWN = 'DOWN'
    LEFT = 'LEFT'
    RIGHT = 'RIGHT'
    VIEW='VIEW'
    HELP='HELP'
    QUIT='Q'
    SAVE='SAVE'
   
    @property
    def options(self):
        return ['UP','DOWN','LEFT','RIGHT','VIEW','INVENTORY','HELP','SAVE','LOAD','Q','PICK']
        #self.cell_options = ['PICK',''] TODO: Think a way of separating these
    
    def __str__(self):
        # - INVENTORY -> Show all items currently in the player’s inventory |
        # - PICK -> Pick up an item and save in inventory
        # - LOAD -> Load the previously saved game state |
        # - R -> Restart game, reset back to defaults
        # 
        return """   COMMANDS:
    - VIEW -> Show room layout the current room's description, available exits, and visible items
    - UP | DOWN | LEFT | RIGHT -> Move the player in a specified direction. E.g. `UP` will go 1 up
    - HELP -> List all available commands and a short description of each |
    - SAVE -> Save the current game state so you can resume later
    - Q -> Quit the game without saving
    """
    
    def valid_commmand(self,_command:str)->bool:
        return _command in self.options
    
    
    
