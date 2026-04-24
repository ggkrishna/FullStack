from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

@app.route('/html')
def return_html():
    return render_template("rnd.html")

@app.route('/rnd/<a>/<b>')
def rnd_html(a,b):
    return render_template("jinja.html",title=a,body=b)

if __name__ == '__main__':
    app.run(debug=True)
