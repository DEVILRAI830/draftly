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
    
    # 1. Level Filter
    target_levels = level_map.get(level.lower() if level else "", [1, 2, 3, 4, 5])
    filtered_projects = [p for p in projects if p['difficulty'] in target_levels]
    
    if not filtered_projects:
        message = "No exact level match, showing general projects."
        filtered_projects = projects 

    # 2. Domain Filter
    if domain:
        domain_match = [
            p for p in filtered_projects 
            if domain.lower() in p.get('domain', '').lower()
        ]
        if domain_match:
            filtered_projects = domain_match
        else:
            message = f"{message} No domain match, showing other projects.".strip()

    # 3. Handle Skill Matching / Random Selection
    if not user_skills:
        # Backfill if filters are too strict to reach 6
        if len(filtered_projects) < 6:
            extra_needed = 6 - len(filtered_projects)
            pool = [p for p in projects if p not in filtered_projects]
            filtered_projects += random.sample(pool, min(extra_needed, len(pool)))
        
        selected = random.sample(filtered_projects, k=min(6, len(filtered_projects)))
        return _format_projects(selected, user_skills, c, message)

    # 4. Compute TF-IDF Similarity
    user_input = " ".join([s.lower() for s in user_skills])
    corpus = [" ".join([skill.lower() for skill in p['skills']]) for p in filtered_projects]

    vectorizer = TfidfVectorizer()
    if not corpus:
        return _format_projects(random.sample(projects, 6), user_skills, c, "Fallback")

    tfidf_matrix = vectorizer.fit_transform(corpus + [user_input])
    similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    scores = list(enumerate(similarity[0]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    top_projects = []
    for i, score in scores:
        p = filtered_projects[i]
        top_projects.append(_build_project_dict(p, user_skills, c, score, message))
        # FIXED: Limit changed from 3 to 6
        if len(top_projects) == 6:
            break

    # 5. FINAL BACKFILL: Ensure 6 projects even if filtered pool was small
    if len(top_projects) < 6:
        already_picked_titles = [tp['title'] for tp in top_projects]
        remaining = [p for p in projects if p['title'] not in already_picked_titles]
        num_needed = 6 - len(top_projects)
        
        extras = random.sample(remaining, min(num_needed, len(remaining)))
        for p in extras:
            # Add extras with a match score of 0
            top_projects.append(_build_project_dict(p, user_skills, c, 0, message))

    return top_projects

def _build_project_dict(p, user_skills, c, score, message):
    difficulty = min(int(p['difficulty'] * c['difficulty_factor']), 5)
    
    # Handle time/team formatting carefully to avoid errors
    time_val = p['time'].split()[0]
    time = f"{int(int(time_val) * c['time_factor'])} weeks"
    
    team_val = p['team'].split()[0]
    team = f"{int(int(team_val) * c['team_factor'])} members" if "member" in p['team'] else p['team']
    
    return {
        "title": p["title"],
        "skills": p["skills"],
        "skills_to_learn": [s for s in p["skills"] if s.lower() not in [us.lower() for us in user_skills]],
        "difficulty": difficulty,
        "time": time,
        "team": team,
        "roadmap": p.get("roadmap", ["Design DB", "Build backend", "Integrate frontend", "Test", "Deploy"]),
        "match_score": round(float(score), 2) if score is not None else 0,
        "domain": p.get("domain", "General"),
        "status": message
    }

def _format_projects(project_list, user_skills, complexity_factors, message):
    return [_build_project_dict(p, user_skills, complexity_factors, 0, message) for p in project_list]