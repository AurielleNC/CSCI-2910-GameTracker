from flask import Flask, render_template, request, redirect
import requests

app = Flask(__name__)

# ------------------------------------------------------------------------------------------
# HOME PAGE
# ------------------------------------------------------------------------------------------

# display all games from the API
@app.route("/")
def home():

    # get all games from FastAPI
    response = requests.get("http://127.0.0.1:8000/games")

    games = response.json()

    return render_template("index.html", games=games)



# ------------------------------------------------------------------------------------------
# CREATE GAME
# ------------------------------------------------------------------------------------------

# display and process the game creation form
@app.route("/create", methods=["GET", "POST"])
def create():

    if request.method == "POST":

        game = {
            "title": request.form["title"],
            "year": int(request.form["year"]),
            "genre": request.form["genre"],
            "player_mode": request.form["player_mode"]
        }

        # send new game to the API
        requests.post(
            "http://127.0.0.1:8000/games",
            json=game
        )

        return redirect("/")

    return render_template("create.html")


# ------------------------------------------------------------------------------------------
# HOME PAGE
# ------------------------------------------------------------------------------------------

# display details for one game
@app.route("/game/<int:game_id>")
def game_details(game_id):

    response = requests.get(
        f"http://127.0.0.1:8000/games/{game_id}"
    )

    game = response.json()

    return render_template(
        "details.html",
        game=game
    )


# ------------------------------------------------------------------------------------------
# DELETE GAME
# ------------------------------------------------------------------------------------------

# delete a game
@app.route("/delete/<int:game_id>")
def delete_game(game_id):

    requests.delete(
        f"http://127.0.0.1:8000/games/{game_id}"
    )

    return redirect("/")

# ------------------------------------------------------------------------------------------
# EDIT GAME
# ------------------------------------------------------------------------------------------

# display and process the edit form
@app.route("/edit/<int:game_id>", methods=["GET", "POST"])
def edit_game(game_id):

    if request.method == "POST":

        updated_game = {
            "title": request.form["title"],
            "year": int(request.form["year"]),
            "genre": request.form["genre"],
            "player_mode": request.form["player_mode"]
        }

        # send updated data to the API
        requests.put(
            f"http://127.0.0.1:8000/games/{game_id}",
            json=updated_game
        )

        return redirect("/")

    # Get existing game information
    response = requests.get(
        f"http://127.0.0.1:8000/games/{game_id}"
    )

    game = response.json()

    return render_template(
        "edit.html",
        game=game
    )

# ------------------------------------------------------------------------------------------

# runs Flask locally
if __name__ == "__main__":
    app.run(debug=True)

