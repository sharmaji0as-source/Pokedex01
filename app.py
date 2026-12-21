from flask import Flask, render_template,request
from api_client import get_pokemon,PokemonApiError

app = Flask(__name__)
@app.route("/")
def index():
        name =request.args.get("name","").strip()
        pokemon = None,
        error = None
        if name :
            try:
                pokemon = get_pokemon(name)
                if pokemon is None: 
                    error =("Pokemon nhi mila")
            except PokemonApiError:
                error("Api se jawab nhi mila dubara try kro!")
        return render_template("index.html",pokemon=pokemon,error=error)

if __name__ == "__main__":
    app.run(debug=True)

