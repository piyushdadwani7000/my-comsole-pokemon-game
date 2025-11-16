import csv
import random
import requests
from rich import print

my_pokemon_HP=0
my_pokemon_ATK=0
my_pokemon_DF=0


with open("pokemon.csv", "r") as pokemon_stats:
    stats_getter = list(csv.DictReader(pokemon_stats))
    is_confirmed=False
    while is_confirmed==False:
        my_pokemon = input("Enter the pokemon you want: ")
        for pokemon in stats_getter:
            if pokemon['Name'].casefold() == my_pokemon.casefold():
                my_pokemon_ATK=int(pokemon["Attack"])
                my_pokemon_DF=int(pokemon["Defense"])
                my_pokemon_HP=int(pokemon["HP"])
                print(f"Name: {my_pokemon}, ATK: {my_pokemon_ATK},Defense: {my_pokemon_DF},HP: {my_pokemon_HP}\n")
        confirm=int(input("Select this pokemon?: (1 for yes 0 for no) "))
        if confirm==1: 
            is_confirmed=True
            print("pokemon locked")
    data=list(stats_getter)

op_pokemon=random.choice(data)
op_pokemon_attack=int(op_pokemon['Attack'])
op_pokemon_defence=int(op_pokemon['Defense'])
op_pokemon_hp=int(op_pokemon['HP'])
print(op_pokemon["Name"],op_pokemon["Attack"],op_pokemon["Defense"],op_pokemon["HP"])
print(f"Now we'll train your pokemon to learn moves. Refer to bulbapedia for the moves your {my_pokemon}")
# pokemon move learning
my_pokemon_r=requests.get(f"https://pokeapi.co/api/v2/pokemon/{my_pokemon}/")
my_pokemon_moves=my_pokemon_r.json()["moves"]
my_pokemon_move_list=[]
for move in my_pokemon_moves:
    pokemon_move=requests.get(f"https://pokeapi.co/api/v2/move/{move['move']['name']}/").json()
    effects=pokemon_move['effect_entries']
    for entry in effects:
        if entry['language']['name']=='en':
            print(f"[bold red]{move['move']['name']}[/bold red]\n{entry['effect']}\n")
    
moves_confirmed=False
while not moves_confirmed:
    move_input=input(f"Enter the {len(my_pokemon_move_list)+1}th move from the above list: ")   
    for move in my_pokemon_moves:
        if move['move']['name']==move_input.casefold() and move['move']['name'] not in my_pokemon_move_list:
            my_pokemon_move_list.append(move['move']['name'])
            my_pokemon_moves.remove(move)
    if len(my_pokemon_move_list)==4 or len(my_pokemon_moves)==0:
        moves_confirmed=True
print("Your pokemon is equipped to use moves: ")
for move in my_pokemon_move_list:
    print(move)
while True:
    
    ask_to_change=input("These are your pokemon moves, do you wanna change them? (Enter nothing to say no or type anythng else to say yes): ")
    if not ask_to_change:
        break
    move_to_change=input("Enter the move to change: ")
    move_to_change_with=input("Enter the move to change with: ")
    if move_to_change not in my_pokemon_move_list:
        print("move not in the list")
    for moves in my_pokemon_moves:
        if moves['move']['name']==move_to_change_with:
            my_pokemon_move_list[my_pokemon_move_list.index(f"{move_to_change}")]=move_to_change_with
    for move in my_pokemon_move_list:
        print(move)
print("Now let's get battling shall we?\n")



move_number=0

while True:
    
    if my_pokemon_HP<=0:
        print("Game over, you lost :(\n")
        should_go_on=input("One more round?: ")
        if not should_go_on:
            break
    elif op_pokemon_hp<=0:
        print("Game over, you won :)\n")
        should_go_on=input("One more round?: ")
        if not should_go_on:
            break
    my_turn=input("Enter your move name: ")
    while my_turn not in my_pokemon_move_list:
        my_turn=input("Sorry, but i can't grant you this move out of my butt, select the one in the list: ")
    op_pokemon_hp-=(my_pokemon_ATK-(op_pokemon_defence//2))
    my_pokemon_HP-=(op_pokemon_attack-(my_pokemon_DF//2))
    move_number+=1
    print(f"After {move_number}th move, we have your pokemon at {my_pokemon_HP}, and your opponent's pokemon at {op_pokemon_hp}")    





