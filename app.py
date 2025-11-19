from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("base.html")

# Add more routes here for additional pages

if __name__ == "__main__":
    app.run(debug=True)