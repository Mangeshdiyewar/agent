import dspy
from typing import List, Dict

class CoderSignature(dspy.Signature):
    """
    Choose the right tool to execute the current step of the plan and generate the parameters for it.
    """
    plan: List[str] = dspy.InputField(desc="The overall plan.")
    current_step: str = dspy.InputField(desc="The current step to execute.")
    available_tools: str = dspy.InputField(desc="A list of available tools.")
    tool_name: str = dspy.OutputField(desc="The name of the tool to use.")
    tool_parameters: Dict[str, str] = dspy.OutputField(desc="The parameters for the tool.")

class CoderAgent:
    def __init__(self, tools: List):
        self.coder = dspy.Predict(CoderSignature)
        self.tools = {tool.__name__: tool for tool in tools}
        self.available_tools = "\n".join([f"- {tool.__name__}: {tool.__doc__}" for tool in tools])

    def __call__(self, plan: List[str], current_step_index: int) -> str:
        """
        Execute the current step of the plan.
        """
        current_step = plan[current_step_index]
        result = self.coder(
            plan=plan,
            current_step=current_step,
            available_tools=self.available_tools
        )

        tool_name = result.tool_name
        tool_parameters = result.tool_parameters

        if tool_name in self.tools:
            tool = self.tools[tool_name]
            try:
                output = tool(**tool_parameters)
                return output
            except Exception as e:
                return f"Error executing tool {tool_name}: {e}"
        else:
            return f"Unknown tool: {tool_name}"
