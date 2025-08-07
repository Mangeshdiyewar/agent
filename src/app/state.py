from typing import TypedDict, List, Dict

class AgentState(TypedDict):
    """
    The state of the agentic system.
    """
    request: str
    plan: List[str]
    current_step: int
    files: Dict[str, str]
    errors: List[str]
