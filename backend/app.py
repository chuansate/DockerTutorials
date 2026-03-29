from flask import Flask, jsonify
from flask_cors import CORS

STUDENTS = [
    {"name": "Ali", "age": 33},
    {"name": "May", "age": 20},
    {"name": "Albert Eistein", "age": 33},
    {"name": "Max Planck", "age": 88},
    {"name": "Le Chatelier", "age": 36},
]

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})
# Comment out the sections, one by one
# 1. Simple python app
print("HI from python")

# 2. backend app serving one endpoint only
# @app.route("/hello", methods=["GET"])
# def hello():
#     return "Hello, World!"

# 3. backend app serving two endpoints at the same time, to show caching feature by Docker and how to rebuild image
# @app.route("/students", methods=["GET"])
# def students():
#     return jsonify(STUDENTS)

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000)