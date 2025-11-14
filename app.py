# app.py
from flask import Flask
from api.routes import api_bp

app = Flask(__name__, template_folder="templates")
app.register_blueprint(api_bp, url_prefix="/api")

@app.route("/", methods=["GET"])
def index():
    from flask import render_template
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
