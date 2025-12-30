from flask import Flask, render_template, request
from model import get_sentiment_recommendations

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = []

    if request.method == 'POST':
        username = request.form['username']
        recommendations = get_sentiment_recommendations(username)

    return render_template(
        'index.html',
        recommendations=recommendations
    )

if __name__ == '__main__':
    app.run(debug=True)
