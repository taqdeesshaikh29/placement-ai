
"""Skill Gap Agent for PlacementAI."""

# Initial technical requirements for supported job roles.
JOB_ROLE_REQUIREMENTS = {
    "Python Developer": [
        "Python", "Flask", "Django", "SQL",
        "REST API", "Git", "Data Structures"
    ],

    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "Python", "SQL", "MongoDB",
        "REST API", "Git"
    ],

    "AI/ML Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Artificial Intelligence", "SQL",
        "Data Structures"
    ],

    "Software Engineer": [
        "Python", "Java", "JavaScript",
        "Data Structures", "SQL", "Git",
        "REST API"
    ],

    "Frontend Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Git"
    ],

    "Backend Developer": [
        "Python", "Java", "Flask", "Django",
        "Node.js", "SQL", "MongoDB",
        "REST API", "Git"
    ],
}


def analyze_skill_gaps(resume_skills, target_role):
    """
    Compare extracted resume skills with job-role requirements.

    Returns matched skills, missing skills and a match percentage.
    """

    if not isinstance(resume_skills, list):
        raise ValueError("Resume skills must be provided as a list.")

    if target_role not in JOB_ROLE_REQUIREMENTS:
        raise ValueError("Unsupported job role.")

    # Normalize skill names for case-insensitive comparison.
    student_skills = {
        skill.strip().casefold()
        for skill in resume_skills
        if isinstance(skill, str) and skill.strip()
    }

    required_skills = JOB_ROLE_REQUIREMENTS[target_role]

    matched_skills = [
        skill for skill in required_skills
        if skill.casefold() in student_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.casefold() not in student_skills
    ]

    match_percentage = round(
        len(matched_skills) / len(required_skills) * 100
    )

    skill_gaps = [
        {
            "skill": skill,
            "status": "missing",
            "priority": "high"
        }
        for skill in missing_skills
    ]

    return {
        "target_role": target_role,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_gaps": skill_gaps,
        "match_percentage": match_percentage,
        "assessment_type": "resume_keyword_comparison",
        "note": (
            "A missing skill means it was not identified in the resume. "
            "It does not prove the student lacks that skill."
        )
    }
