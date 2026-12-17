
"""LangGraph orchestrator for PlacementAI."""

from langgraph.graph import StateGraph, START, END

from app.ai_engine.state import PlacementState
from app.ai_engine.resume_analyzer import analyze_resume
from app.ai_engine.skill_gap_agent import analyze_skill_gaps
from app.ai_engine.study_planner import generate_study_plan


def build_placement_graph(config=None, hours_per_week=7):
    """
    Build a workflow connecting the three PlacementAI agents.

    config: Flask configuration dictionary or another
            dictionary containing LLM settings.
    """

    llm_config = config if config is not None else {}

    # Agent 1: Resume Analyzer
    def resume_analyzer_node(state: PlacementState):
        result = analyze_resume(
            llm_config,
            state["resume_text"]
        )

        return {
            "skills": result["skills"]
        }

    # Agent 2: Skill Gap Analyzer
    def skill_gap_node(state: PlacementState):
        result = analyze_skill_gaps(
            state["skills"],
            state["target_role"]
        )

        return {
            "skill_gaps": result["skill_gaps"]
        }

    # Agent 3: Study Planner
    def study_planner_node(state: PlacementState):
        result = generate_study_plan(
            state["skill_gaps"],
            hours_per_week
        )

        return {
            "study_plan": result["study_plan"]
        }

    # Create the LangGraph workflow.
    workflow = StateGraph(PlacementState)

    workflow.add_node("resume_analyzer", resume_analyzer_node)
    workflow.add_node("skill_gap_agent", skill_gap_node)
    workflow.add_node("study_planner", study_planner_node)

    # Define execution order.
    workflow.add_edge(START, "resume_analyzer")
    workflow.add_edge("resume_analyzer", "skill_gap_agent")
    workflow.add_edge("skill_gap_agent", "study_planner")
    workflow.add_edge("study_planner", END)

    return workflow.compile()
