# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from pymongo import MongoClient
# from utils.logic import generate_project
# import os
# import urllib.parse

# app = Flask(__name__)
# CORS(app)

# # 1. Database Configuration
# password = urllib.parse.quote_plus('Devilr@i830')
# MONGO_URI = f"mongodb+srv://draftly_user:{password}@cluster0.4opxtyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# client = MongoClient(MONGO_URI)
# db = client.get_database("Draftly")
# # This is your "shelf" where all generated ideas will be stored
# ideas_collection = db.get_collection("generated_ideas")

# @app.route('/')
# def home():
#     return "Flask API Running"

# @app.route('/generate', methods=['POST'])
# def generate():
#     data = request.get_json()
    
#     skills = data.get('skills', [])
#     level = data.get('level')
#     domain = data.get('domain')
#     complexity = data.get('complexity', 'basic')

#     # Generate the project logic
#     result = generate_project(
#         user_skills=skills, 
#         level=level, 
#         domain=domain, 
#         complexity=complexity
#     )

#     # --- AUTO-SAVE TO MONGODB ---
#     try:
#         # We save a copy of the result directly into Atlas
#         ideas_collection.insert_one(result.copy()) 
#     except Exception as e:
#         print(f"Database save failed: {e}")
#     # ----------------------------

#     return jsonify(result)

# @app.route('/db-check')
# def db_check():
#     try:
#         client.admin.command('ping')
#         return jsonify({"status": "Success", "database": "Connected"})
#     except Exception as e:
#         return jsonify({"status": "Error", "message": str(e)}), 500

# if __name__ == '__main__':
#     # Use port from environment (for Render) or default to 10000
#     port = int(os.environ.get("PORT", 10000))
#     app.run(host='0.0.0.0', port=port)


from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from utils.logic import generate_project
import os
import urllib.parse
from datetime import datetime

app = Flask(__name__)
CORS(app)

# 1. MongoDB Connection Setup
# Password is URL-encoded to handle special characters like '@'
password = urllib.parse.quote_plus('Devilr@i830')
MONGO_URI = f"mongodb+srv://draftly_user:{password}@cluster0.4opxtyf.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

try:
    client = MongoClient(MONGO_URI)
    db = client.get_database("Draftly")
    # This collection will store the user info + generated projects
    history_collection = db.get_collection("generation_history")
    print("Connected to MongoDB Atlas successfully")
except Exception as e:
    print(f"MongoDB Connection Error: {e}")

@app.route('/')
def home():
    return "Draftly Flask API is Running"

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    
    # Extract User Info from Frontend
    user_name = data.get('name', 'Anonymous')
    user_semester = data.get('semester', 'N/A')
    
    # Extract Project Preferences
    skills = data.get('skills', [])
    level = data.get('level', 'beginner')
    domain = data.get('domain', 'web')
    complexity = data.get('complexity', 'basic')

    # Run the logic to get 6 projects
    result = generate_project(
        user_skills=skills, 
        level=level, 
        domain=domain, 
        complexity=complexity
    )

    # --- SAVE TO DATABASE ---
    try:
        record = {
            "user_metadata": {
                "name": user_name,
                "semester": user_semester,
                "timestamp": datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
            },
            "input_criteria": {
                "skills": skills,
                "level": level,
                "domain": domain
            },
            "generated_output": result
        }
        history_collection.insert_one(record)
    except Exception as e:
        print(f"Failed to save to Database: {e}")

    return jsonify(result)

@app.route('/db-check')
def db_check():
    try:
        client.admin.command('ping')
        return jsonify({
            "status": "Success", 
            "database": "Connected",
            "collection": "generation_history"
        })
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)}), 500

if __name__ == '__main__':
    # Dynamically pick port for Render deployment
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)