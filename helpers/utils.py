import json 
from colorama import Fore,init

init(autoreset=True)

def get_characters()->list[dict[str, str]]:
    characters = []
    with open("./assets/characters.txt", "r") as file:
        content = file.read().rstrip().split('\n')
        for line in content:
            name,house,strength,weakness = line.split(',')
            characters.append({
            'name':name,
            'house':house,
            'strength':strength,
            'weakness':weakness
            })
    return characters
    
def get_room(room:str)->dict[str,str]:
    with open('./assets/game_data.json','r') as file:
        data = json.load(file)
        return data['rooms'][room.title()]
    
def printify(text:str, title=''):
    border =  f'{Fore.CYAN}{"~~~~~~~~~~~~~~~~~~~~"*2}{title}{"~~~~~~~~~~~~~~~~~~~~"*2}'
    output = f"""
    {border}
    {text}
    {border}
    """
    print(output)
    

def flatten(nested_list):
    flat_list = []
    for sublist in nested_list:
        for item in sublist:
            flat_list.append(item)
    return flat_list

def matrix(flat_list,size):
    matrix_list = []
    for i in range(0,size*size,size):
        matrix_list.append(flat_list[i:size+i])
    return matrix_list

def find_in_matrix(matrix:list[list], target):
    for r, row in enumerate(matrix):
        for c, item in enumerate(row):
            if item == target:
                return (r, c)  
    return None
