
import pytest

from app.ai_engine.orchestrator import build_placement_graph


def test_pipeline_generates_complete_results():
    graph = build_placement_graph()

    result = graph.invoke({
        "student_id": 1,
        "resume_text": "Python, Flask, HTML, CSS, SQL and Git",
        "target_role": "Python Developer"
    })

    assert "Python" in result["skills"]
    assert "Django" in [
        gap["skill"] for gap in result["skill_gaps"]
    ]
    assert len(result["study_plan"]) > 0


def test_pipeline_rejects_unsupported_role():
    graph = build_placement_graph()

    with pytest.raises(ValueError, match="Unsupported job role"):
        graph.invoke({
            "student_id": 1,
            "resume_text": "Python, Flask and SQL",
            "target_role": "Cybersecurity Analyst"
        })


def test_pipeline_handles_no_missing_skills():
    graph = build_placement_graph()

    result = graph.invoke({
        "student_id": 1,
        "resume_text": (
            "Python Flask Django SQL REST API Git Data Structures"
        ),
        "target_role": "Python Developer"
    })

    assert result["skill_gaps"] == []
    assert result["study_plan"] == []
