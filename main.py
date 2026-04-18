from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello API"

@app.route("/data")
def data():
    return jsonify({"name": "Ali", "age": 20})

app.run(debug=True)
