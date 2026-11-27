from flask import Flask
blog = 'Привет, это мой первый пост в блоге. <br> Создать этот сайт мне помог Flask'
app = Flask(__name__)

@app.route("/")
def hello_world():
    return blog

app.run(debug=True)
