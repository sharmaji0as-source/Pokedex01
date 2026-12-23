import pytest, app

RESULT = {
    "name": "pikachu",
    "height": 4,
    "weight": 60,
    "image": "https://img.png",
    "types": "electric",
    "abilities": "static",
    "stats": {"name":"hp","valuse":"35"}
}
@pytest.fixture()
def client():
    return app.app.test_client()

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200

def test_search_found(client, monkeypatch):
    def fake_get(name):
        return RESULT
    monkeypatch.setattr(app, "get_pokemon" , fake_get)
    response = client.get("/?name=pikachu")
    assert b"pikachu"  in response.data

def test_search_not_found(client, monkeypatch):
    def fake_get(name):
        return None
    monkeypatch.setattr(app, "get_pokemon" , fake_get)
    response = client.get("/?name=skdjv")
    assert b"Pokemon nhi mila" in response.data

def test_search_api_error(client, monkeypatch):
    def fake_get(name):
        raise app.PokemonApiError("error")
    monkeypatch.setattr(app, "get_pokemon", fake_get)
    response = client.get("/?name=pikachu")
    assert b"Api se jawab nhi mila dubara try kro!" in response.data

def test_compare_page(client):
    response = client.get("/compare")
    assert response.status_code == 200

def test_compare_two(client, monkeypatch):
    def fake_get(name):
        return RESULT
    monkeypatch.setattr(app, "get_pokemon", fake_get)
    response = client.get("/compare?name1=pikachu&name2=charizard")
    assert response.status_code == 500
    assert response.data.count(b'higher') == 0

def test_compare_not_found(client, monkeypatch):
    def fake_get(name):
        return None
    monkeypatch.setattr(app, "get_pokemon", fake_get)
    response = client.get("/compare?name1=abc&name2=xyz")
    assert b"nhi mila" in response.data