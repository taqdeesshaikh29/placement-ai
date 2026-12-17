
"""Study Planner Agent for PlacementAI."""

# Learning topics and estimated hours for each skill.
SKILL_LEARNING_GUIDE = {
    "Django": {
        "topics": "Django basics, models, views, templates and CRUD",
        "hours": 8,
        "task": "Build a simple Django application."
    },
    "REST API": {
        "topics": "HTTP methods, JSON, API routes and Flask REST APIs",
        "hours": 6,
        "task": "Create a REST API using Flask."
    },
    "Data Structures": {
        "topics": "Arrays, strings, lists, stacks, queues and searching",
        "hours": 12,
        "task": "Solve beginner-level DSA problems using Python."
    },
    "Java": {
        "topics": "OOP concepts, collections and Java fundamentals",
        "hours": 10,
        "task": "Build a small Java application."
    },
    "JavaScript": {
        "topics": "Variables, functions, DOM and asynchronous JavaScript",
        "hours": 8,
        "task": "Build an interactive webpage."
    },
    "React": {
        "topics": "Components, props, state and hooks",
        "hours": 10,
        "task": "Build a small React application."
    },
    "Machine Learning": {
        "topics": "Supervised learning, unsupervised learning and model evaluation",
        "hours": 12,
        "task": "Build a basic prediction model."
    },
    "Deep Learning": {
        "topics": "Neural networks, activation functions and training",
        "hours": 12,
        "task": "Build a simple neural network project."
    },
    "Artificial Intelligence": {
        "topics": "AI fundamentals, search algorithms and intelligent systems",
        "hours": 8,
        "task": "Implement a basic AI problem-solving program."
    },
    "MongoDB": {
        "topics": "Collections, documents and CRUD operations",
        "hours": 6,
        "task": "Create a database and perform CRUD operations."
    },
    "Git": {
        "topics": "Repositories, commits, branches and merging",
        "hours": 4,
        "task": "Upload a project to GitHub."
    },
    "SQL": {
        "topics": "Queries, joins, grouping and subqueries",
        "hours": 8,
        "task": "Solve SQL practice questions."
    },
    "HTML": {
        "topics": "Semantic HTML, forms and page structure",
        "hours": 4,
        "task": "Create a structured webpage."
    },
    "CSS": {
        "topics": "Selectors, box model, flexbox and responsive design",
        "hours": 6,
        "task": "Design a responsive webpage."
    },
    "Python": {
        "topics": "Python fundamentals, functions, collections and OOP",
        "hours": 8,
        "task": "Solve Python coding problems."
    },
    "Flask": {
        "topics": "Routing, templates, forms and database integration",
        "hours": 8,
        "task": "Build a small Flask application."
    },
    "Node.js": {
        "topics": "Node.js fundamentals, modules and Express",
        "hours": 8,
        "task": "Build a basic backend application."
    },
    "REST API": {
        "topics": "HTTP methods, JSON, API routes and Flask REST APIs",
        "hours": 6,
        "task": "Create a REST API using Flask."
    },
}


def generate_study_plan(skill_gaps, hours_per_week=7):
    """Generate a learning plan from the student's missing skills."""

    if not isinstance(skill_gaps, list):
        raise ValueError("Skill gaps must be provided as a list.")

    if not isinstance(hours_per_week, (int, float)) or hours_per_week <= 0:
        raise ValueError("Hours per week must be greater than zero.")

    plan = []
    total_hours = 0

    for gap in skill_gaps:
        if not isinstance(gap, dict):
            continue

        skill = gap.get("skill")

        if not isinstance(skill, str):
            continue

        if gap.get("status") != "missing":
            continue

        guide = SKILL_LEARNING_GUIDE.get(skill)

        if not guide:
            continue

        total_hours += guide["hours"]

        plan.append({
            "skill": skill,
            "topics": guide["topics"],
            "estimated_hours": guide["hours"],
            "priority": gap.get("priority", "medium"),
            "practice_task": guide["task"]
        })

    estimated_weeks = (
        (total_hours + hours_per_week - 1) // hours_per_week
    )

    return {
        "study_plan": plan,
        "total_skills": len(plan),
        "total_hours": total_hours,
        "hours_per_week": hours_per_week,
        "estimated_weeks": estimated_weeks
    }
