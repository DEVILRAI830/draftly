import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.data import projects  # your dataset

def generate_project(user_skills=None, level=None, domain=None, complexity="basic"):
    user_skills = user_skills or []
    message = ""

    complexity_map = {
        "basic": {"difficulty_factor": 1, "time_factor": 1, "team_factor": 1},
        "pro": {"difficulty_factor": 1.5, "time_factor": 2, "team_factor": 1.5}
    }
    c = complexity_map.get(complexity.lower(), complexity_map["basic"])

    level_map = {
        "beginner": [1, 2],
        "intermediate": [2, 3, 4],
        "advanced": [4, 5]
    }
    
    # 1. Level Filter (Strict Requirement)
    target_levels = level_map.get(level.lower() if level else "", [1, 2, 3, 4, 5])
    filtered_projects = [p for p in projects if p['difficulty'] in target_levels]
    
    if not filtered_projects:
        message = "no projects in the difficulty level and show projects with other difficulty levels."
        filtered_projects = projects 

    # 2. Domain Filter (Strict Priority)
    if domain:
        domain_match = [
            p for p in filtered_projects 
            if domain.lower() in p.get('domain', '').lower()
        ]
        if domain_match:
            filtered_projects = domain_match
        else:
            message = f"{message} no projects in domain and show other projects with same difficulty".strip()
            # Keep filtered_projects (which are level-filtered)

    # 3. Handle Skill Matching / Random Selection
    # If no skills, or level/domain filters resulted in random selection needs
    if not user_skills:
        # random.sample ensures no duplicate projects are selected
        selected = random.sample(filtered_projects, k=min(6, len(filtered_projects)))
        return _format_projects(selected, user_skills, c, message)

    # Compute TF-IDF similarity for skilled users
    user_input = " ".join([s.lower() for s in user_skills])
    corpus = [" ".join([skill.lower() for skill in p['skills']]) for p in filtered_projects]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus + [user_input])
    similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    scores = list(enumerate(similarity[0]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    top_projects = []
    for i, score in scores:
        p = filtered_projects[i]
        # Logic to format and adjust complexity
        top_projects.append(_build_project_dict(p, user_skills, c, score, message))
        if len(top_projects) == 3:
            break

    return top_projects

def _build_project_dict(p, user_skills, c, score, message):
    difficulty = min(int(p['difficulty'] * c['difficulty_factor']), 5)
    time = f"{int(int(p['time'].split()[0]) * c['time_factor'])} weeks"
    team = f"{int(int(p['team'].split()[0]) * c['team_factor'])} members" if "member" in p['team'] else p['team']
    
    return {
        "title": p["title"],
        "skills": p["skills"],
        "skills_to_learn": [s for s in p["skills"] if s.lower() not in [us.lower() for us in user_skills]],
        "difficulty": difficulty,
        "time": time,
        "team": team,
        "roadmap": p.get("roadmap", ["Design DB", "Build backend", "Integrate frontend", "Test", "Deploy"]),
        "match_score": round(score, 2) if score is not None else None,
        "domain": p.get("domain", "General"),
        "status": message
    }

def _format_projects(project_list, user_skills, complexity_factors, message):
    return [_build_project_dict(p, user_skills, complexity_factors, None, message) for p in project_list]