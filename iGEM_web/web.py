from flask import Flask, render_template, request, redirect

app = Flask(__name__)

app.config['JSON_AS_ASCII'] = False
@app.route('/')
def index():  # put application's code here
    return redirect("home")
@app.route('/home')
def home():
    return render_template("home.html")

@app.route('/introduction')
def introduction():
    return render_template("introduction.html")

@app.route('/teams')
def teams():
    return render_template("teams.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
