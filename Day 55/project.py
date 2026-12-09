from flask import Flask
import random

random_number = random.randint(0, 9)
print(random_number)

app = Flask(__name__)


@app.route('/')
def home():
    return "<h1>Guess a number between 0 and 9</h1>" \
           "<img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'/>"


@app.route("/<int:guess>")
def guess_number(guess):
    if guess > random_number:
        return "<h1 style='color: purple'>Too high, try again!</h1>" \
               "<img src='https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3enJ3eTFpcTFpbHcwN2lrdTVqdzlpa2FqMDEzbjg5cW44ajV0cjJhbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/wNlglQ2xWDuGgmfKGR/giphy.gif'/>"

    elif guess < random_number:
        return "<h1 style='color: red'>Too low, try again!</h1>"\
               "<img src='https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3N3F5YnI4ejI3a2FuN2phOHEzc2Y5dTZrdDc3enB1c3JkMWEzMzg4cyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/Puc4FZWExJc0E/giphy.gif'/>"
    else:
        return "<h1 style='color: green'>You found me!</h1>" \
               "<img src='https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3emU4cWhrMDh5ODRyMjVkcGtjbDFzbHN2ZXducjY1dG04cXlpdWlzMyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/C3AjhNlO4SAtSNdAmY/giphy.gif'/>"


if __name__ == "__main__":
    app.run(debug=True)