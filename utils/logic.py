import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.data import projects  # your dataset

def generate_project(user_skills=None, level=None, domain=None, complexity="basic"):
    """
    Generate top 3 recommended projects based on user skills, optional level, optional domain, and complexity.
    Returns: list of dicts with title, skills, skills_to_learn, difficulty, time, team, roadmap, match_score, domain
    """
    user_skills = user_skills or []

    # ----------------------------
    # Complexity adjustment
    # ----------------------------
    complexity_map = {
        "basic": {"difficulty_factor": 1, "time_factor": 1, "team_factor": 1},
        "pro": {"difficulty_factor": 1.5, "time_factor": 2, "team_factor": 1.5}
    }
    c = complexity_map.get(complexity.lower(), complexity_map["basic"])

    # ----------------------------
    # Case: only domain provided
    # ----------------------------
    if not user_skills and not level and domain:
        domain_projects = [
            p for p in projects
            if domain.lower() in p.get('domain', '').lower()
        ]
        if domain_projects:
            selected = random.sample(domain_projects, k=min(3, len(domain_projects)))
        else:
            selected = random.sample([p for p in projects if p['difficulty'] <= 2], k=3)
        return _format_projects(selected, user_skills, c)

    # ----------------------------
    # Zero-skill user (no skills)
    # ----------------------------
    if not user_skills:
        beginner_projects = [p for p in projects if p['difficulty'] <= 2]
        if domain:
            domain_filtered = [
                p for p in beginner_projects
                if domain.lower() in p.get('domain', '').lower()
            ]
            if domain_filtered:
                beginner_projects = domain_filtered
        selected = random.sample(beginner_projects, k=min(3, len(beginner_projects)))
        return _format_projects(selected, user_skills, c)

    # ----------------------------
    # Skilled user: filter by level
    # ----------------------------
    level_map = {
        "beginner": [1, 2],
        "intermediate": [2, 3, 4],
        "advanced": [4, 5]
    }
    allowed_difficulties = level_map.get(level.lower(), [1,2,3,4,5]) if level else [1,2,3,4,5]
    filtered_projects = [p for p in projects if p['difficulty'] in allowed_difficulties]

    # ----------------------------
    # Filter by domain with bypass
    # ----------------------------
    if domain:
        domain_filtered = [
            p for p in filtered_projects
            if domain.lower() in p.get('domain', '').lower()
        ]
        if domain_filtered:
            filtered_projects = domain_filtered

    # ----------------------------
    # Fallback if no projects remain
    # ----------------------------
    if not filtered_projects:
        filtered_projects = [p for p in projects if p['difficulty'] in allowed_difficulties]

    # ----------------------------
    # Compute TF-IDF similarity
    # ----------------------------
    user_input = " ".join([s.lower() for s in user_skills])
    corpus = [" ".join([skill.lower() for skill in p['skills']]) for p in filtered_projects]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus + [user_input])
    similarity = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    scores = list(enumerate(similarity[0]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    # ----------------------------
    # Pick top 3 projects and adjust by complexity
    # ----------------------------
    top_projects = []
    for i, score in scores:
        p = filtered_projects[i]
        difficulty = min(int(p['difficulty'] * c['difficulty_factor']), 5)
        time = f"{int(int(p['time'].split()[0]) * c['time_factor'])} weeks"
        team = f"{int(int(p['team'].split()[0]) * c['team_factor'])} members" if "member" in p['team'] else p['team']

        top_projects.append({
            "title": p["title"],
            "skills": p["skills"],
            "skills_to_learn": [s for s in p["skills"] if s.lower() not in [us.lower() for us in user_skills]],
            "difficulty": difficulty,
            "time": time,
            "team": team,
            "roadmap": p.get("roadmap", ["Design DB", "Build backend", "Integrate frontend", "Test", "Deploy"]),
            "match_score": round(score, 2),
            "domain": p.get("domain", "General")
        })
        if len(top_projects) == 3:
            break

    return top_projects

# ----------------------------
# Helper function to format random selections
# ----------------------------
def _format_projects(project_list, user_skills, complexity_factors):
    formatted = []
    for p in project_list:
        difficulty = min(int(p['difficulty'] * complexity_factors['difficulty_factor']), 5)
        time = f"{int(int(p['time'].split()[0]) * complexity_factors['time_factor'])} weeks"
        team = f"{int(int(p['team'].split()[0]) * complexity_factors['team_factor'])} members" if "member" in p['team'] else p['team']

        formatted.append({
            "title": p["title"],
            "skills": p["skills"],
            "skills_to_learn": [s for s in p["skills"] if s not in user_skills],
            "difficulty": difficulty,
            "time": time,
            "team": team,
            "roadmap": p.get("roadmap", ["Design DB", "Build backend", "Integrate frontend", "Test", "Deploy"]),
            "match_score": None,
            "domain": p.get("domain", "General")
        })
    return formatted