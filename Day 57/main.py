from flask import Flask, render_template
import random
import datetime
import requests

app = Flask(__name__)


@app.route('/')
def home():
    random_number= random.randint(1,10)
    current_year = datetime.datetime.now().year
    return render_template('index.html',num = random_number,year=current_year)

@app.route('/guess/<name>')
def guess(name):
    response1 = requests.get('https://api.agify.io', params={'name': name})
    gender = response1.json()[ "gender"]

    response2 = requests.get('https://api.agify.io', params={'name': name})
    age = response2.json()["age"]

    return render_template('guess.html',name = name ,gender = gender, age = age)


@app.route('/blog')
def blog():
    response = requests.get('https://api.npoint.io/c790b4d5cab58020d391')
    return render_template('blog.html', posts=response.json())


if __name__ == "__main__":
    app.run(debug=True)

