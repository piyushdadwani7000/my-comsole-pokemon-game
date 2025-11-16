import requests
name=input("Enter the name of the pokemon: ")
pokemon_info=requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}")
moves=pokemon_info.json()['moves']
for move in moves:
    print('-',f'{move['move']['name']}')
