from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from utils.logic import generate_project
import os
import urllib.parse

app = Flask(__name__)
CORS(app)

# 1. Database Configuration
password = urllib.parse.quote_plus('Devilr@i830')
MONGO_URI = f"mongodb+srv://draftly_user:{password}@cluster0.4opxtyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(MONGO_URI)
db = client.get_database("Draftly")
# This is your "shelf" where all generated ideas will be stored
ideas_collection = db.get_collection("generated_ideas")

@app.route('/')
def home():
    return "Flask API Running"

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    
    skills = data.get('skills', [])
    level = data.get('level')
    domain = data.get('domain')
    complexity = data.get('complexity', 'basic')

    # Generate the project logic
    result = generate_project(
        user_skills=skills, 
        level=level, 
        domain=domain, 
        complexity=complexity
    )

    # --- AUTO-SAVE TO MONGODB ---
    try:
        # We save a copy of the result directly into Atlas
        ideas_collection.insert_one(result.copy()) 
    except Exception as e:
        print(f"Database save failed: {e}")
    # ----------------------------

    return jsonify(result)

@app.route('/db-check')
def db_check():
    try:
        client.admin.command('ping')
        return jsonify({"status": "Success", "database": "Connected"})
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)}), 500

if __name__ == '__main__':
    # Use port from environment (for Render) or default to 10000
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)