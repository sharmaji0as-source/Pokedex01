import requests
BASE_URL = "https://pokeapi.co/api/v2/pokemon"

class PokemonApiError (Exception):
    pass

def get_pokemon(name):
    name = name.strip().lower()
    if not name:
        None
    url = f"{BASE_URL}/{name}"

    try:
        response = requests.get(url,timeout=5)

        if response.status_code == 404:
            return None
        
    
        response.raise_for_status()
        data = response.json()
        return{
            "name":data['name'],
            "height":data['height'],
            "weight":data['weight'],
            "image":data['sprites']['front_default'],
            "types":[t['type']['name'] for t in data['types']],
            "abilities":[a['ability']['name'] for a in data['abilities']],
            "stats": [{'name': s['stat']['name'],'value': s['base_stat']} for s in data ['stats']],
        }
    except requests.exceptions.RequestException:
        raise PokemonApiError("glt hai ","error")

print (get_pokemon("Pikachu "))
    


    
