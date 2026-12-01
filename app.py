
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "Collaborative Directory",
        "message": "Welcome to our collaborative project!",
        "status": "Running successfully"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Flask"
    })

@app.route("/about")
def about():
    return jsonify({
        "project": "Collaborative Directory",
        "version": "1.0",
        "description": "A Flask application built collaboratively using GitHub and Docker."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
