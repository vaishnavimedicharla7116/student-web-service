
from flask import Flask, jsonify

app = Flask(__name__)


students = [
    {"id": 1, "name": "ravi", "branch": "cse"},
    {"id": 2, "name": "sita", "branch": "ECE"},
    {"id": 3, "name": "kiran", "branch": "IT"}
]

@app.route('/student', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/')
def home():
    return "Welcome to student web service"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


