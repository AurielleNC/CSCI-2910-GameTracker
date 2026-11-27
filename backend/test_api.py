from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# ------------------------------------------------------------------------------------------
# TESTING THE CRRUDS
# ------------------------------------------------------------------------------------------

# testing get all games
def test_get_games():
    response = client.get("/games")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)

# ------------------------------------------------------------------------------------------

# testing add a game
def test_create_game():
    game = {
        "title": "Roblox",
        "year": 2026,
        "player_mode": "Both",
        "genre": "Sandbox"
    }

    response = client.post("/games", json=game)

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Game added"

# ------------------------------------------------------------------------------------------

# test get A game
def test_get_game():
    response = client.get("/games/2")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 2

# ------------------------------------------------------------------------------------------

# test update a game
def test_update_game():
    updated_game = {
        "title": "Updated Game",
        "year": 2025,
        "player_mode": "Both",
        "genre": "Adventure"
    }

    response = client.put("/games/4", json=updated_game)

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Game updated"

# ------------------------------------------------------------------------------------------

# testing delete a game
def test_delete_game():
    response = client.delete("/games/5")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Game deleted"


# ------------------------------------------------------------------------------------------