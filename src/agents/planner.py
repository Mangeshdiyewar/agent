import dspy
from typing import List

class PlannerSignature(dspy.Signature):
    """
    Generate a step-by-step plan to accomplish a coding task.
    """
    request: str = dspy.InputField(desc="The user's request.")
    plan: List[str] = dspy.OutputField(desc="A list of steps to accomplish the task.")

class PlannerAgent:
    def __init__(self):
        self.planner = dspy.Predict(PlannerSignature)

    def __call__(self, request: str) -> List[str]:
        """
        Generate a plan for the given request.
        """
        result = self.planner(request=request)
        return result.plan
