import pytest,requests,api_client
SAMPLE = {
    "name":'pikachu',
    "height": 4,
    "weight": 60,
    "sprites": {'front_default': 'https://img.png'},
    "types": [
        {'type': {'name': 'electric'}}
    ],
    "abilities": [
        {'ability': {'name': 'static'}}
    ],
    "stats": [
        {'base_stat': 35, 'stat': {'name' :'hp' }}
    ],
}

class FakeResponse:
    def __init__(self, status_code=200, data=None):
        self.status_code = status_code
        self.data = data 
    def json(self):
        return self.data
    def raise_for_status(self):
        pass

@pytest.fixture(autouse=True)
def clear_cache():
    api_client.cache.clear()

def test_empty_name():
    assert api_client.get_pokemon("  ") is None
    assert api_client.get_pokemon("  ") is None

def test_valid_pokemon(monkeypatch):
    def fake_get(url, timeout): 
        return FakeResponse(200, SAMPLE)

        
    monkeypatch.setattr(api_client.requests,"get",fake_get)
    result = api_client.get_pokemon("Pikachu ")
    assert  result["name"] == "pikachu"
    assert result["types"] == ["electric"]
    assert result["abilities"] == ["static"]
    assert result["stats"][0]["value"] == 35

def test_not_found(monkeypatch):
    def fake_get(url, timeout):
        return FakeResponse (404)
    monkeypatch.setattr(api_client.requests, "get", fake_get)
    assert api_client.get_pokemon("skdjv") is None

def test_api_error(monkeypatch):
    def fake_get(url, timeout):
        raise requests.exceptions.RequestException()
    monkeypatch.setattr(api_client.requests, "get", fake_get)
    with pytest.raises(api_client.PokemonApiError):
        api_client.get_pokemon("pikachu")

def test_cache_used(monkeypatch):
    calls= []
    def fake_get(url, timeout):
        calls.append(url)
        return FakeResponse(200, SAMPLE)
    monkeypatch.setattr(api_client.requests, "get", fake_get)
    api_client.get_pokemon("pikachu")
    api_client.get_pokemon("Pikachu ")
    assert len(calls) == 1

def test_not_found_not_cached(monkeypatch):
    calls = []
    def fake_get(url, timeout):
        calls.append(url)
        return FakeResponse(404)
    monkeypatch.setattr(api_client.requests, "get", fake_get)
    api_client.get_pokemon("skdjv")
    api_client.get_pokemon("skdjv")
    assert len(calls) == 2
