from flask import Flask, render_template,request
from api_client import get_pokemon,PokemonApiError

app = Flask(__name__)
@app.route("/")
def index():
        name =request.args.get("name","").strip()
        pokemon = None
        error = None
        if name :
            try:
                pokemon = get_pokemon(name)
                if pokemon is None: 
                    error =("Pokemon nhi mila")
            except PokemonApiError:
                error = "Api se jawab nhi mila dubara try kro!"
        return render_template("index.html",pokemon=pokemon,error=error)

@app.route("/compare")
def compare():
    name1 = request.args.get("name1","").strip()
    name2 = request.args.get("name2","").strip()
    pokemon1 = None
    pokemon2 = None
    error1 = None
    error2 = None
    if name1:
        try:
            pokemon1 = get_pokemon(name1)
            if pokemon1 is None:
                error1 =" nhi mila !"
        except PokemonApiError:
            error1 = "Api nhi mili"
    if name2:
        try:
            pokemon2 = get_pokemon(name2)
            if pokemon2 is None:
                error2 = " nhi mila !"
        except PokemonApiError:
            error2 = "Api nhi mili !"

    return render_template("compare.html",name1=name1,pokemon1=pokemon1,error1=error1,name2=name2,pokemon2=pokemon2,error2=error2)

if __name__ == "__main__":
    app.run(debug=True)

