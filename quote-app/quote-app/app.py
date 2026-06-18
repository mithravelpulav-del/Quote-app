from flask import Flask, render_template

app = Flask(__name__)

# Direct quotes (no DB needed)
quotes = [
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("Be yourself; everyone else is already taken.", "Oscar Wilde"),
    ("Success is not final, failure is not fatal.", "Winston Churchill"),
    ("Do what you can, with what you have.", "Theodore Roosevelt"),
    ("Dream big and dare to fail.", "Norman Vaughan")
]

@app.route('/')
def index():
    return render_template('index.html', quotes=quotes)

if __name__ == '__main__':
    app.run(debug=True)