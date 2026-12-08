import random
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Game state
lucky_number = random.randint(1, 100)
attempts = 0
game_over = False


@app.route("/")
def home():
    # Browser ko templates/index.html bhejta hai
    return render_template("index.html")


@app.route("/guess", methods=["POST"])
def guess():
    global attempts, game_over

    if game_over:
        return jsonify(message="The game is over. Start a new game.")

    try:
        user_num = int(request.get_json()["guess"])
    except (TypeError, ValueError, KeyError):
        return jsonify(message="Please enter a valid number!")

    attempts += 1

    if user_num == lucky_number:
        game_over = True
        message = "You Won The Game. Game Over!!"
    elif user_num < lucky_number:
        message = "Too Low"
    else:
        message = "Too High"

    return jsonify(message=message, attempts=attempts)


@app.route("/reset", methods=["POST"])
def reset():
    global lucky_number, attempts, game_over
    lucky_number = random.randint(1, 100)
    attempts = 0
    game_over = False
    return jsonify(message="New game started!")


if __name__ == "__main__":
    app.run(debug=True)