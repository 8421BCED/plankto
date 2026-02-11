from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/mainui")
def mainui():
    return render_template("mainui.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/docs")
def docs():
    return "Docs coming soon"

# Routes for mainui pages
@app.route("/home-content")
def home_content():
    return render_template("home-content.html")

@app.route("/menu-content")
def menu_content():
    return render_template("menu.html")

@app.route("/folder-content")
def folder_content():
    return render_template("folder.html")

@app.route("/settings-content")
def settings_content():
    return render_template("settings.html")

@app.route("/assist-content")
def assist_content():
    return render_template("assist.html")

if __name__ == "__main__":
    app.run(debug=True)