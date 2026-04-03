from flask import Flask, request, jsonify
from utils.logic import generate_project
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

@app.route('/')
def home():
    return "Flask API Running"

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()

    # get user skills from request
    skills = data.get('skills', [])  # default empty list if not provided

    # call ML function
    result = generate_project(skills)

    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)