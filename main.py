from flask import Flask
import random
blog = ["Какая твоя любимая игра?",
 "В какой игре у тебя больше всего часов?",
 "Какой была твоя первая игра?"]
app = Flask(__name__)

@app.route("/")
def hello_world():
    return random.choice(blog)

app.run(debug=True)
