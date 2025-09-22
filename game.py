from colorama import Fore,init
from helpers.constants import MESSAGES
from player import Player
from room import Room
from commands import Command
from save_load import save_game
from helpers.utils import find_in_matrix, flatten, get_characters, get_room, matrix, printify
from random import choice, shuffle

init(autoreset=True)
class Game():
    def __init__(self,trial=0):
        self.trial = trial
        self.player = Player()
        self.room = Room()
        self.world = []
        self.size=5+trial
    
    def create_world(self):
        for r in range(self.size):
            row = '🔳'*(self.size)
            self.world.append(list(row))
    
    def connect_room_to_world(self):
        flat_world = flatten(self.world)
        items_list = [self.player.icon]
        
        for _exit in self.room.exits:
            items_list.append(_exit['icon'])
        
        for item in self.room.items:
            items_list.append(item['icon'])
            
        for i in range(len(items_list)):
            flat_world[i] = items_list[i]

        shuffle(flat_world)
        self.world = matrix(flat_world,self.size)
        self.player.position = find_in_matrix(self.world,self.player.icon)
        
     
    def record_player_movement(self,old_pos,new_pos):
        row=new_pos[0]
        col=new_pos[1]
        
        in_maze = row in range(self.size) and col in range(self.size)
        
        if not(row==old_pos[0] and col==old_pos[1]) and in_maze:
            self.world[row][col] = self.player.icon
            self.world[old_pos[0]][old_pos[1]] = '🔳'
            self.player.position = new_pos
        
        
    def level_up(self):
        self.trial+=1
        
    def get_world(self):
        world='\n'
        for row in self.world:    
            world+=f"""   \t\t\t\t\t{''.join(row)}\n"""
        world+=f'''\t\t\t\tPOSITION - ROW: {self.player.position[0]+1} & COL: {self.player.position[1]+1}\n'''
        return world
    
    def show_character_options(self, characters:list[dict[str,str]]):
        print('\n   Available Characters: ')
        for i in range(len(characters)):
            print(f'   {i+1}: ',characters[i]['name'])
        print('')
        
    def is_trialing(self):
        return self.trial in [1,2,3]
    
    def choose_character(self):
        chars = get_characters()
        binary_options = ['Y','N']
        while self.player.name == '':
            choose_char = input('Would you love to choose a character? >>> [Y/N]: ').upper()
            if choose_char in binary_options:
                if choose_char == 'Y':
                    self.show_character_options(chars)
                    char_selection = input('Choose who you want to venture the trials with? >>> [1-5]: ')
                    chosen_character = chars[int(char_selection)-1]
                    self.player = Player(chosen_character['name'], chosen_character['house'])
                else: 
                    print('''
                          NB! a Player has been randomly assigned!!''')
                    chosen_character = choice(chars)
                    self.player = Player(**chosen_character)
                    
            else:
                print(MESSAGES['INVALID_INPUT'])
    
    
    def setup(self):
        initial_room='library'
        room_info = get_room(initial_room)
        
        self.create_world()
        self.room = Room('library',**room_info)
        
        print(MESSAGES['WELCOME'])
        printify(MESSAGES['OBJECTIVE'], 'OBJECTIVE')
        
        self.choose_character()
        printify(self.player, title='Player Info')
        
        self.connect_room_to_world()
        print(Command('HELP'))
        
    
    def get_state(self):
        #TODO: Manage State
        pass
        
    def run(self):
        option = ''
        
        self.setup()
        
        while option.upper()!=Command.QUIT.value:
            option = input(f'{Fore.LIGHTGREEN_EX}What do you want to do? >> ').upper()
           
            if Command('HELP').valid_commmand(option):
                if option==Command.VIEW.value:
                    print(self.room)
                    printify(self.get_world(),self.room.name.title())
                if option==Command.HELP.value:
                    print(Command('HELP'))
                if option==Command.SAVE.value:
                    save_game()
                if option == Command.UP.value:
                    current_position = self.player.position
                    (r,c)=self.player.move_up()
                    new_pos = (current_position[0]+r,current_position[1]+c)
                    self.record_player_movement(current_position,new_pos)
                    printify(self.get_world(),self.room.name.title())
                if option == Command.DOWN.value:
                    current_position = self.player.position
                    r,c=self.player.move_down()
                    new_pos = (current_position[0]+r,current_position[1]+c)
                    self.record_player_movement(current_position,new_pos)
                    printify(self.get_world(),self.room.name.title())
                    
                if option == Command.RIGHT.value:
                    current_position = self.player.position
                    r,c=self.player.move_right()
                    new_pos = (current_position[0]+r,current_position[1]+c)
                    self.record_player_movement(current_position,new_pos)
                    printify(self.get_world(),self.room.name.title())
                    
                if option == Command.LEFT.value:
                    current_position = self.player.position
                    r,c=self.player.move_left()
                    new_pos = (current_position[0]+r,current_position[1]+c)
                    self.record_player_movement(current_position,new_pos)
                    printify(self.get_world(),self.room.name.title())
            else:
                print(MESSAGES['INVALID_INPUT'])
                
                
        exit('Exiting... Goodbye, Hope you play again')
                
            
    """     match trial:
                        case 1:
                            self.room.update_room('')
                        case 2: 
                            self.room.update_room('')
                        case _:
                            self.room.update_room('library') """
    