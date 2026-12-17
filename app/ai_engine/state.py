
from typing import TypedDict, NotRequired


class PlacementState(TypedDict):
    """
    Shared state passed between PlacementAI agents.

    Each agent reads the information it needs
    and updates the relevant fields.
    """

    student_id: int
    resume_text: str
    target_role: str

    skills: NotRequired[list[str]]
    skill_gaps: NotRequired[list[dict[str, str]]]
    study_plan: NotRequired[list[dict[str, str]]]
    errors: NotRequired[list[str]]
